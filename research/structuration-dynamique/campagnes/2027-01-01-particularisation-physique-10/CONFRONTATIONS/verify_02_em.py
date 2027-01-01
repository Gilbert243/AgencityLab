import sympy as s,json
I=s.I;c=s.Rational(3,5); h=s.Rational(4,5)
M=lambda z:s.Matrix([[c,I*z*h],[I*h/z,c]])
U=M(1)*M(2);V=M(2)*M(1)
T=lambda Q:s.simplify(4/s.Abs(sum(Q))**2)
assert sum(U)==sum(V) and T(U)==T(V)==s.Rational(25,34)
W=M(3)
assert s.trace(U*W)==s.trace(V*W)==-s.Rational(66,25)
assert T(U*W)==s.Rational(225,466)
assert T(V*W)==s.Rational(140625,273586)
D=s.Matrix([[1,0,-1],[-1,1,0],[0,-1,1]])
v=s.Matrix([1,-2,1]);N=v*v.T/3; B=[0,2]; K=[1]
red=lambda L:L.extract(B,B)-L.extract(B,K)*L.extract(K,K).inv()*L.extract(K,B)
A=D*D.T; A1=D*s.diag(2,1,1)*D.T
assert red(A+N)==red(A)
assert red(A1+N)-red(A1)==s.Matrix([[1,-1],[-1,1]])/39
print(json.dumps({'initial_T':str(T(U)), 'after_T':[str(T(U*W)),str(T(V*W))], 'triangle_original_delta':str(red(A+N)-red(A)), 'triangle_after_delta':str(red(A1+N)-red(A1))}))
