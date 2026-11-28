import struct
import sys
import lz4.block

def read_cstr(data: bytes, pos: int):
    end = data.index(b"\x00", pos)
    return data[pos:end].decode("utf-8"), end + 1

def align16(n: int) -> int:
    return (n + 15) & ~15

def swap_lz4_tokens(data: bytes, from_type5: bool = True) -> bytes:
    out = bytearray(data)
    pos = 0
    n = len(out)
    while pos < n:
        token = out[pos]
        if from_type5:
            lit_len = token & 0x0F
            match_len = token >> 4
        else:
            lit_len = token >> 4
            match_len = token & 0x0F
        out[pos] = ((token & 0x0F) << 4) | (token >> 4)
        pos += 1

        if lit_len == 15:
            while pos < n:
                b = out[pos]
                lit_len += b
                pos += 1
                if b != 255:
                    break

        pos += lit_len
        if pos >= n:
            break

        pos += 2
        if pos > n:
            raise ValueError("Block LZ4 bị cắt ngang ở vị trí offset.")

        if match_len == 15:
            while pos < n:
                b = out[pos]
                match_len += b
                pos += 1
                if b != 255:
                    break
    return bytes(out)

def convert_bundle(in_path: str, out_path: str, mode: str):
    with open(in_path, "rb") as f:
        raw = f.read()

    pos = 0
    signature, pos = read_cstr(raw, pos)
    if signature != "UnityFS":
        raise ValueError(f"Không phải file UnityFS: {signature}")

    version = struct.unpack_from(">I", raw, pos)[0]; pos += 4
    unity_ver, pos = read_cstr(raw, pos)
    unity_rev, pos = read_cstr(raw, pos)
    _, comp_info_size, uncomp_info_size, flags = struct.unpack_from(">QIII", raw, pos)
    pos += 20

    info_at_end = bool(flags & 0x80)
    need_pad_after_info = bool(flags & 0x200)
    info_comp_type = flags & 0x3F

    if version >= 7:
        pos = align16(pos)

    if info_at_end:
        blocks_start = pos
        info_start = len(raw) - comp_info_size
        comp_info = raw[info_start:info_start + comp_info_size]
    else:
        comp_info = raw[pos:pos + comp_info_size]
        pos += comp_info_size
        if need_pad_after_info:
            pos = align16(pos)
        blocks_start = pos

    if info_comp_type == 0:
        uncomp_info = comp_info
    elif info_comp_type in (2, 3):
        uncomp_info = lz4.block.decompress(comp_info, uncompressed_size=uncomp_info_size)
    elif info_comp_type == 5:
        uncomp_info = lz4.block.decompress(
            swap_lz4_tokens(comp_info, from_type5=True),
            uncompressed_size=uncomp_info_size,
        )
    else:
        raise ValueError(f"Kiểu nén BlockInfo không hỗ trợ: {info_comp_type}")

    ipos = 0
    data_hash = uncomp_info[ipos:ipos + 16]; ipos += 16
    block_count = struct.unpack_from(">i", uncomp_info, ipos)[0]; ipos += 4
    blocks = []
    for _ in range(block_count):
        u_size, c_size, b_flags = struct.unpack_from(">IIH", uncomp_info, ipos)
        ipos += 10
        blocks.append((u_size, c_size, b_flags))
    dir_raw = uncomp_info[ipos:]

    bpos = blocks_start
    new_blocks_info = []
    new_blocks_data = bytearray()

    for idx, (u_size, c_size, b_flags) in enumerate(blocks):
        chunk = raw[bpos:bpos + c_size]
        bpos += c_size
        b_comp = b_flags & 0x3F
        b_rest = b_flags & ~0x3F

        if mode == "decode":
            if b_comp == 5:
                std_chunk = swap_lz4_tokens(chunk, from_type5=True)
                # Kiểm tra giải nén để đảm bảo dữ liệu toàn vẹn 100%
                check = lz4.block.decompress(std_chunk, uncompressed_size=u_size)
                if len(check) != u_size:
                    raise ValueError(f"Block {idx} lệch kích thước sau khi giải nén.")
                new_blocks_data.extend(std_chunk)
                new_blocks_info.append((u_size, len(std_chunk), b_rest | 3))
            else:
                new_blocks_data.extend(chunk)
                new_blocks_info.append((u_size, c_size, b_flags))
        elif mode == "encode":
            if b_comp == 0:
                std_chunk = lz4.block.compress(chunk, mode="high_compression", store_size=False)
                t5_chunk = swap_lz4_tokens(std_chunk, from_type5=False)
                new_blocks_data.extend(t5_chunk)
                new_blocks_info.append((u_size, len(t5_chunk), b_rest | 5))
            elif b_comp in (2, 3):
                t5_chunk = swap_lz4_tokens(chunk, from_type5=False)
                new_blocks_data.extend(t5_chunk)
                new_blocks_info.append((u_size, len(t5_chunk), b_rest | 5))
            else:
                new_blocks_data.extend(chunk)
                new_blocks_info.append((u_size, c_size, b_flags))

    new_uncomp_info = bytearray()
    new_uncomp_info.extend(data_hash)
    new_uncomp_info.extend(struct.pack(">i", len(new_blocks_info)))
    for u_size, c_size, b_flags in new_blocks_info:
        new_uncomp_info.extend(struct.pack(">IIH", u_size, c_size, b_flags))
    new_uncomp_info.extend(dir_raw)

    new_comp_info = lz4.block.compress(bytes(new_uncomp_info), mode="high_compression", store_size=False)
    new_flags = (flags & ~0x3F) | 3

    header_prefix = (
        signature.encode("utf-8") + b"\x00"
        + struct.pack(">I", version)
        + unity_ver.encode("utf-8") + b"\x00"
        + unity_rev.encode("utf-8") + b"\x00"
    )
    header_end = len(header_prefix) + 20
    pad1 = align16(header_end) - header_end if version >= 7 else 0

    body = bytearray(b"\x00" * pad1)
    if info_at_end:
        body.extend(new_blocks_data)
        body.extend(new_comp_info)
    else:
        body.extend(new_comp_info)
        if need_pad_after_info:
            cur = header_end + len(body)
            body.extend(b"\x00" * (align16(cur) - cur))
        body.extend(new_blocks_data)

    total_size = header_end + len(body)
    final_header = header_prefix + struct.pack(
        ">QIII", total_size, len(new_comp_info), len(new_uncomp_info), new_flags
    )

    with open(out_path, "wb") as f:
        f.write(final_header)
        f.write(body)

    print(f"Xong [{mode}]: {out_path} ({len(blocks)} block, Unity {unity_rev})")

if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("decode", "encode"):
        print("Cách dùng: python ex_astris_ab.py <decode|encode> <file_vao.ab> <file_ra.ab>")
        sys.exit(1)
    convert_bundle(sys.argv[2], sys.argv[3], sys.argv[1])