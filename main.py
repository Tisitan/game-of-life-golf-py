import os
n, n, value, out = open('/input/'+os.listdir('/input')[0]).read().split( None, 3)
n = int(n) + 1
for value in range(int(value)): value ='.'*n+'.'+out; out =''.join(w<'#'and w or('...#'+w+'.....')[value.count('#',v+n,v+n+3)+value.count('#',v+n+n,v+n+n+3)+value.count('#',v,v+3)]for v,w in enumerate(out))
open('/output/'+os.listdir('/input')[0].split('.')[0]+'.out','w').write(out)