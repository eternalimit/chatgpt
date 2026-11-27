import socket,struct,json,sqlite3,sys,os
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey,Ed25519PublicKey

def enc(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def verify(k,p,s):Ed25519PublicKey.from_public_bytes(bytes.fromhex(k)).verify(bytes.fromhex(s),enc(p))
def handle(c,uid,db,cfg,key):
 if uid!=cfg['executor_uid']:raise ValueError('peer')
 p=c['request'];verify(cfg['owner'],p,c['authorization'])
 if set(p)!={'id','action','destination'} or p['action']!='record' or p['destination']!='local-test' or not isinstance(p['id'],str) or not p['id']:raise ValueError('scope')
 with db:
  db.execute('BEGIN IMMEDIATE');row=db.execute('SELECT p,s FROM effects WHERE id=?',(p['id'],)).fetchone()
  if row:
   r=json.loads(row[0]);verify(cfg['service'],r,row[1]);
   if r['request']!=p:raise ValueError('conflict')
   return {'receipt':r,'signature':row[1]}
  r={'request':p,'result':True};s=key.sign(enc(r)).hex();db.execute('INSERT INTO effects VALUES(?,?,?)',(p['id'],enc(r),s));return {'receipt':r,'signature':s}
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());key=Ed25519PrivateKey.from_private_bytes(Path(cfg['key']).read_bytes());db=sqlite3.connect(cfg['db']);db.execute('CREATE TABLE IF NOT EXISTS effects(id TEXT PRIMARY KEY,p BLOB,s TEXT)');db.commit()
 sock=socket.socket(socket.AF_UNIX);sock.bind(cfg['socket']);os.chmod(cfg['socket'],0o666);sock.listen(32)
 while True:
  c,_=sock.accept()
  with c:
   try:
    c.settimeout(2);uid=struct.unpack('3i',c.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))[1];raw=c.makefile('rb').readline(65537);assert len(raw)<=65536;out=handle(json.loads(raw),uid,db,cfg,key)
   except Exception as e:out={'error':type(e).__name__}
   try:c.sendall(enc(out)+b'\n')
   except OSError:pass
if __name__=='__main__':main()
