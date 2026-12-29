import json,base64; import gente,cena,itens,vigilia,vila,vila2; from lib import *
gente.tudo(); cena.tudo(); itens.tudo(); itens.olhos(); R.seed(20261229); vigilia.tudo(); R.seed(4711); vila.tudo(); R.seed(8118); vila2.tudo(); print(TOT,len(BIN)/1e6); open('../modelos.json','w').write(json.dumps(SAIDA,separators=(',',':'))); open('../modelos.b64','w').write(base64.b64encode(bytes(BIN)).decode())
