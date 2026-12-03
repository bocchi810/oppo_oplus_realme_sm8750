import json,sys
sym_path, vendor_path = sys.argv[1], sys.argv[2]
vendor=json.load(open(vendor_path))
ours={}
for line in open(sym_path, errors='replace'):
    parts=line.rstrip('\n').split('\t')
    if len(parts)>=2:
        try: ours[parts[1]]=int(parts[0],16)
        except Exception: pass
mism=[s for s,c in vendor.items() if s in ours and ours[s] not in c]
missing=[s for s in vendor if s not in ours]
print(f'ABI: ours={len(ours)} vendor={len(vendor)} mismatch={len(mism)} missing={len(missing)}')
for s in mism[:30]: print(' MISMATCH', s, hex(ours[s]), [hex(x) for x in vendor[s][:3]])
for s in missing[:10]: print(' MISSING', s)
if mism or missing:
    print('::warning::ABI 不完全一致，刷机后可能有个别 vendor 模块加载失败')
else:
    print('ABI 完全一致，vendor 模块应可正常加载')
