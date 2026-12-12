from nltk.corpus import inaugural

print("Total speeches:", len(inaugural.fileids()))
print("Last 3 files:", inaugural.fileids()[-3:])

speeches = ['1789-Washington.txt', '1861-Lincoln.txt', '1865-Lincoln.txt', '2009-Obama.txt']

for fid in speeches:
    print(fid, inaugural.words(fid)[:10])

for fid in speeches:
    print(fid[:4], fid[5:-4], len(inaugural.words(fid)))