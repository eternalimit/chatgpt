import socket,json,sys
from pathlib import Path
from daemon import enc,verify
cfg=json.loads(Path(sys.argv[1]).read_text());req=json.load(sys.stdin)
with socket.socket(socket.AF_UNIX) as s:
 s.connect(cfg['socket']);s.sendall(enc(req)+b'\n');out=json.loads(s.makefile('rb').readline())
if 'error' not in out:
 verify(cfg['service'],out['receipt'],out['signature'])
 if out['receipt']!={'request':req['request'],'result':True}:raise ValueError('receipt mismatch')
print(json.dumps(out))
