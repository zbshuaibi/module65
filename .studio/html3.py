import base64,csv,json
c=list(csv.reader(open('BOM.csv')))[1:]
open('K65.html','w').write(open('viewer.template').read().replace('__BINARY__',base64.b64encode(open('K65.glb','rb').read()).decode()).replace('__CATALOG__',json.dumps([r[:-1] for r in c],ensure_ascii=False)))
