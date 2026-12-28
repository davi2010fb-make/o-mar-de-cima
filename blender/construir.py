import json,base64; import gente,cena; from lib import *
gente.tudo(); cena.tudo(); print(TOT,len(BIN)/1e6); open('../modelos.json','w').write(json.dumps(SAIDA,separators=(',',':'))); open('../modelos.b64','w').write(base64.b64encode(bytes(BIN)).decode())
