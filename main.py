import os
n, n, line, out = open('/input/' + os.listdir('/input')[0]).read().split(None, 3)
n = int(n) + 1
for line in range(int(line)): line ='.'*n+'.'+out; out =''.join(c<'#'and c or('...#'+c+'.....')[line.count('#',i+n,i+n+3)+line.count('#',i+n+n,i+n+n+3)+line.count('#',i,i+3)]for i,c in enumerate(out))
open('/output/' + os.listdir('/input')[0].split('.')[0] + '.out', 'w').write(out)