import collections,glob,hashlib,json,re,sys,zipfile
def collect(run):
 def read(file,item):
  with zipfile.ZipFile(glob.glob(str(run)+'/'+file+'/*.zip')[0]) as archive:
   return archive.read(item).decode()
 reports=[json.loads(read('evidence-'+str(i),'evidence.json')) for i in range(1,5)]
 assert [r['shard'] for r in reports]==[1,2,3,4] and all(r['exitCode']==0 for r in reports)
 assert len({r['vcpus'] for r in reports})==1
 suites=[s for r in reports for s in r['suites']]
 names=read('manifest','manifest.txt').splitlines()
 assert len(names)==len(set(names))==555
 assert sorted(names)==sorted(s['file'] for s in suites)
 raw=collections.Counter((s['file'],t['name'],t['status']) for s in suites for t in s['tests'])
 assert collections.Counter(k[2] for k in raw.elements())=={'passed':6349,'pending':280}
 print(run, reports[0]['vcpus'],[r['endMs']-r['startMs'] for r in reports],hashlib.sha256(json.dumps(sorted(raw.elements()),separators=(',',':')).encode()).hexdigest())
 return raw,reports[0]['vcpus']
def diagnostic(rows):
 for f,n,s in rows.elements():
  if f in {'packages/diff-sequences/src/__tests__/index.property.test.ts',*['packages/expect/src/__tests__/matchers-'+m+'.property.test.ts' for m in ['toContain','toEqual','toContainEqual','toStrictEqual']]}:
   n=re.sub(r' \(with seed=-?[0-9]{1,10}\)$',' (with seed=<seed>)',n)
  if f=='packages/jest-get-type/src/__tests__/isPrimitive.test.ts' and n.startswith('.isPrimitive() returns false when given non primitive value of: '):
   n=re.sub(r'"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z"$','"<date>"',n)
  yield f,n,s
a,c=collect(sys.argv[1]);b,d=collect(sys.argv[2])
assert c==d
print('raw differences',sum((a-b).values()),sum((b-a).values()))
print('pending equal',collections.Counter(x for x in a.elements() if x[2]=='pending')==collections.Counter(x for x in b.elements() if x[2]=='pending'))
print('diagnostic equality',collections.Counter(diagnostic(a))==collections.Counter(diagnostic(b)))
sys.exit(0 if a==b else 2)