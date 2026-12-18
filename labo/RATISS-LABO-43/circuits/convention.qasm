OPENQASM 3.0;
include "stdgates.inc";
bit[4] c;
x $3;
c[0] = measure $0;
c[1] = measure $1;
c[2] = measure $2;
c[3] = measure $3;
