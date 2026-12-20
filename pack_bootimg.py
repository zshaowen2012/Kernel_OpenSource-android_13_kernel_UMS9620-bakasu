#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only

"""Pack an Android boot image (header v4) for UMS9620 (SE50) from the stock boot.img layout."""
import argparse
import struct
import sys


def align(x, a=4096):
    return (x + a - 1) & ~(a - 1)


def parse_header(data):
    if data[:8] != b'ANDROID!':
        raise SystemExit('not an Android boot image')
    kernel_size, ramdisk_size, os_version, header_size = struct.unpack_from('<IIII', data, 8)
    header_version, = struct.unpack_from('<I', data, 40)
    return {
        'magic': data[:8],
        'kernel_size': kernel_size,
        'ramdisk_size': ramdisk_size,
        'os_version': os_version,
        'header_size': header_size,
        'header_version': header_version,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--template', required=True, help='stock boot.img used as header/ramdisk template')
    ap.add_argument('--kernel', required=True, help='new kernel Image')
    ap.add_argument('--out', required=True, help='output boot.img')
    ap.add_argument('--ramdisk', help='optional raw ramdisk file (default: reuse template ramdisk)')
    ap.add_argument('--pad-to', type=int, default=0, help='pad output to this size (e.g. 64M)')
    ap.add_argument('--keep-avb-footer', action='store_true',
                    help='keep template partition size, stock vbmeta blob and AVBf footer')
    args = ap.parse_args()

    t = open(args.template, 'rb').read()
    hdr = parse_header(t)
    if hdr['header_version'] != 4:
        raise SystemExit('template is not boot header v4')

    kernel = open(args.kernel, 'rb').read()

    if args.ramdisk:
        ramdisk = open(args.ramdisk, 'rb').read()
    else:
        koff = 4096
        roff = koff + align(hdr['kernel_size'])
        ramdisk = t[roff:roff + hdr['ramdisk_size']]

    # first page holds the v4 header (1584 bytes) plus padding / empty signature area
    out = bytearray(t[:4096])
    struct.pack_into('<I', out, 8, len(kernel))
    struct.pack_into('<I', out, 12, len(ramdisk))

    out += kernel
    out += b'\0' * (align(len(kernel)) - len(kernel))
    out += ramdisk
    out += b'\0' * (align(len(ramdisk)) - len(ramdisk))

    if args.keep_avb_footer:
        if t[-64:-60] != b'AVBf':
            raise SystemExit('template has no AVBf footer')
        _, _, _, _orig_size, vb_off, vb_size = struct.unpack_from('>4sIIQQQ', t, len(t) - 64)
        if len(out) > vb_off or vb_off + vb_size > len(t) - 64:
            raise SystemExit('new content does not fit before stock vbmeta')
        final = bytearray(len(t))  # zero-filled partition-size image
        final[:len(out)] = out
        final[vb_off:vb_off + vb_size] = t[vb_off:vb_off + vb_size]
        final[-64:] = t[-64:]
        out = final
    elif args.pad_to:
        if len(out) > args.pad_to:
            raise SystemExit('image (%d) larger than pad target (%d)' % (len(out), args.pad_to))
        out += b'\0' * (args.pad_to - len(out))

    open(args.out, 'wb').write(out)
    print('wrote %s: %d bytes (kernel %d, ramdisk %d)' % (args.out, len(out), len(kernel), len(ramdisk)))


if __name__ == '__main__':
    main()
