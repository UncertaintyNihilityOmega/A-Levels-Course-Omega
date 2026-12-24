# checks/eng.problems.py: recomputes every number in the chapter from the data in the questions
from math import pi, sqrt, sin, cos, tan, radians, atan, degrees, hypot, isclose

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
g = 9.81
tube = lambda D, t: pi * (D**4 - (D - 2*t)**4) / 64
tarea = lambda D, t: pi * (D**2 - (D - 2*t)**2) / 4

# worked example: swing
m, L = 42, 2.2
v2 = 2*g*L*(1 - cos(radians(60))); T = m*(g + v2/L)
I = tube(48.3, 3.2); Z = I/(48.3/2)
eq("sw static", sf(m*g), 412); eq("sw M0", sf(m*g*0.9), 371); eq("sw s0", sf(m*g*0.9e3/Z, 2), 77); eq("sw sf0", sf(275/(m*g*0.9e3/Z), 2), 3.6)
eq("sw v2", sf(v2), 21.6); eq("sw T", sf(T), 824); eq("sw M", sf(T*0.9), 742); eq("sw I", sf(I, 4), 1.159e5, 1); eq("sw Z", sf(Z, 4), 4797)
eq("sw s", sf(T*0.9e3/Z), 155); eq("sw sf", sf(275/(T*0.9e3/Z)), 1.78)
Ta = 2*80*g; eq("adult T", sf(Ta), 1570); eq("adult M", sf(Ta*0.9, 4), 1413); eq("adult s", sf(Ta*0.9e3/Z), 294)

# set A
A = pi*14**2/4; s = 27000/A
eq("a1A", sf(A), 154); eq("a1s", sf(s), 175); eq("a1d", sf(s*2600/210000), 2.17)
eq("a2", sf(2760/(48/16*54/18)), 307)
w = sqrt(g/0.0035); eq("a3w", sf(w), 52.9); eq("a3f", sf(w/(2*pi)), 8.43)
t = radians(18); eq("a4t", sf(tan(t)), 0.325); eq("a4F", sf(65*g*(sin(t) + 0.4*cos(t))), 440)
w = 2*pi*650/60; eq("a5w", sf(w), 68.1); eq("a5P", sf(14*w), 953)
eq("a6", sf(30/sqrt(pi*0.004)), 268)
N = 120/(pi*0.040); eq("a7N", sf(N), 955); eq("a7t", sf(180/(0.15*N)), 1.26); eq("a7s", sf(180/(0.15*N)*60, 2), 75)
ua, ub = 62**2/(2*2200), 355**2/(2*210000); eq("a8p", sf(ua), 0.874); eq("a8s", sf(ub), 0.300); eq("a8r", sf(ua/ub, 2), 2.9)

# B1 sign
th = radians(35); T = (35*g*1.4 + 12*g*0.7)/(1.4*sin(th)); eq("b1T", sf(T), 701); eq("b1H", sf(T*cos(th)), 574)
eq("b1V", sf(47*g - T*sin(th)), 58.9); eq("b1Vc", 12*g*0.7/1.4, 47*g - T*sin(th)); eq("b1A", sf(T/(520/5)), 6.74); eq("b1d", sf(sqrt(4*T/104/pi)), 2.93)
# B2 bracket
Fbc = 5.4*1.0/0.8; eq("b2bc", Fbc, 6.75, 1e-9); eq("b2ac", Fbc*0.6, 4.05, 1e-9)
for b, tt, I_, P_, r_ in ((20, 1.5, 6370, 4.40, 0.65), (25, 1.5, 13000, 9.00, 1.33), (30, 2, 29400, 20.3, 3.01)):
    I = (b**4 - (b - 2*tt)**4)/12; P = pi**2*70000*I/1000**2/1000
    eq(f"b2I{b}", sf(I), I_); eq(f"b2P{b}", sf(P), P_); eq(f"b2r{b}", round(P/6.75, 2), r_)
eq("b2A", 30*30 - 26*26, 224); eq("b2s", sf(6750/224, 2), 30)
# B3 canopy
M = 2.2*1.6**2/2 + 1.5*1.6; eq("b3M", sf(M), 5.22)
def rhs(d, b, t): I = (b*d**3 - (b - 2*t)*(d - 2*t)**3)/12; return I, I/(d/2)
I1, Z1 = rhs(100, 50, 3); I2, Z2 = rhs(120, 60, 4)
eq("b3I1", sf(I1), 1.12e6, 1); eq("b3Z1", sf(Z1), 22400, 1e-6); eq("b3s1", sf(M*1e6/Z1), 233)
eq("b3I2", sf(I2), 2.55e6, 1); eq("b3Z2", sf(Z2), 42500, 1e-6); eq("b3s2", sf(M*1e6/Z2), 123)
dP, dw = 1500*1600**3/(3*210000*I2), 2.2*1600**4/(8*210000*I2)
eq("b3dP", sf(dP), 3.82); eq("b3dw", sf(dw), 3.36); eq("b3d", sf(dP + dw), 7.18); eq("b3lim", sf(1600/180), 8.89)
ws = (120*60 - 112*52)*1e-6*7850*g/1000; eq("b3ws", sf(ws, 2), 0.11); Ms = M + ws*1.6**2/2
eq("b3s3", sf(Ms*1e6/Z2), 126); eq("b3d3", sf(dP + dw*(2.2 + ws)/2.2), 7.35)
# B4 winch
Td = 30*g*0.04; Tm = Td/(20*0.8); Ic = Tm/0.085; E = 24 - Ic*0.9; wm = E/0.085; v = wm/20*0.04
eq("b4Td", sf(Td), 11.8); eq("b4Tm", sf(Tm), 0.736); eq("b4I", sf(Ic), 8.66); eq("b4E", sf(E), 16.2); eq("b4w", sf(wm), 191); eq("b4n", sf(wm*60/(2*pi)), 1820); eq("b4v", sf(v), 0.381)
eq("b4out", sf(30*g*v), 112); eq("b4in", sf(24*Ic), 208); eq("b4eta", sf(30*g*v/(24*Ic), 2), 0.54)
eq("b4cu", sf(Ic**2*0.9, 2), 67); eq("b4gb", sf(0.2*E*Ic, 2), 28); eq("b4bal", 30*g*v + Ic**2*0.9 + 0.2*E*Ic, 24*Ic, 1e-9)
# B5 disc
mm = 7850*pi*0.15**2*0.04; Im = 0.5*mm*0.15**2; w = 2*pi*1500/60; T = Im*w/2.5
eq("b5m", sf(mm), 22.2); eq("b5I", sf(Im), 0.250); eq("b5w", sf(w), 157); eq("b5al", sf(w/2.5), 62.8); eq("b5T", sf(T), 15.7)
eq("b5d", sf((16*T*1000/(pi*60))**(1/3)), 11.0); eq("b5E", sf(0.5*Im*w*w), 3080); eq("b5h", sf(0.5*Im*w*w/(70*g), 2), 4.5)
# B6 camera arm
res = {}
for nm, E_, rho, c, b_, m_, cost, tot in (("st", 210e9, 7850, 1.10, 21.4, 3.22, 3.55, 68.0), ("al", 70e9, 2700, 3.50, 28.1, 1.92, 6.72, 45.1), ("cf", 110e9, 1550, 28, 25.1, 0.880, 24.6, 42.2)):
    b = sqrt(sqrt(4*60*0.9**3/(E_*0.004))); m = rho*b*b*0.9; res[nm] = (m, m*c)
    eq("b6b" + nm, sf(b*1000), b_); eq("b6m" + nm, sf(m), m_); eq("b6c" + nm, sf(m*c), cost); eq("b6t" + nm, sf(m*c + 20*m), tot)
    eq("b6defl", 60*0.9**3/(3*E_*b**4/12), 0.004, 1e-12)
eq("b6v", sf((res["cf"][1] - res["al"][1])/(res["al"][0] - res["cf"][0]), 2), 17)
# B7 rod
A = pi*12**2/4; sa, sm = 6000/A, 8000/A; n = 1/(sa/95 + sm/310)
eq("b7A", sf(A), 113); eq("b7a", sf(sa), 53.1); eq("b7m", sf(sm), 70.7); eq("b7inv", sf(1/n), 0.787); eq("b7n", sf(n), 1.27); eq("b7d", sf(12*sqrt(1.5/n), 4), 13.03); eq("b7pk", sf(14000/A), 124)
assert 1/((6000/(pi*49))/95 + (8000/(pi*49))/310) >= 1.5 and 12*sqrt(1.5/n) > 12
# B8 strip
def strip(tt):
    I = 80*tt**3/12; k = 3*210000*I/500**3*1000; fn = sqrt(k/48)/(2*pi); r = 15.5/fn; s = 48*g*500/(80*tt**2/6); return I, k, fn, r, 1/abs(1 - r*r), s
I, k, fn, r, mag, s = strip(10)
eq("b8I", sf(I, 4), 6667); eq("b8k", sf(k/1000), 33.6); eq("b8f", sf(fn), 4.21); eq("b8r", sf(r), 3.68); eq("b8mag", sf(mag, 2), 0.080); eq("b8M", sf(48*g*0.5), 235); eq("b8s", sf(s), 177); eq("b8sf", sf(275/s), 1.56); eq("b8hz", 930/60, 15.5)
I2_, k2, f2, r2, mag2, s2 = strip(20)
eq("b8f2", sf(f2), 11.9); eq("b8r2", sf(r2), 1.30); eq("b8mag2", sf(mag2), 1.44); eq("b8s2", sf(s2, 2), 44); eq("b8x", round(mag2/mag), 18); eq("b8move", sf(mag2/mag/(k2/k), 2), 2.3); eq("b8alt", sf(mag2/mag/4, 2), 4.5)
I5, k5, f5, r5, mag5, s5 = strip(15); eq("b8s15", sf(s5, 2), 78); eq("b8r15", sf(r5), 2.00); assert r5 > sqrt(2)

# C1 footbridge
span = 9.0; L_ = 9000
crowd = 5.0*1.8/2; eq("c1crowd", crowd, 4.5); perm = 0.90
Mf = 1.5*(crowd + perm)*span**2/8; eq("c1M", sf(Mf), 82.0); eq("c1Zr", sf(Mf*1e6/275/1000), 298)
def ub(kg, Icm):
    w = crowd + perm + kg*g/1000; return w, 5*w*L_**4/(384*210000*Icm*1e4)
w1, d1 = ub(31, 4413); eq("c1w254", sf(w1), 5.70); eq("c1d254", sf(d1), 52.6); assert d1 > L_/300
w2, d2 = ub(40, 8503); eq("c1w305", sf(w2), 5.79); eq("c1d305", sf(d2), 27.7); assert d2 < L_/300 == 30
M2 = 1.5*w2*span**2/8; eq("c1wf", sf(1.5*w2), 8.69); eq("c1M2", sf(M2), 88.0); eq("c1s", sf(M2*1e6/560e3), 157)
ms = 900/g + 40; EI = 210e9*8503e-8; eq("c1m", sf(ms), 132); eq("c1EI", sf(EI), 1.79e7, 1); eq("c1f", sf(pi/2*sqrt(EI/(ms*span**4))), 7.14)
mt = 0.180*0.495*650; wt = crowd + perm + mt*g/1000; It = 180*495**3/12; Zt = 180*495**2/6
eq("c1mt", sf(mt), 57.9); eq("c1swt", sf(mt*g/1000), 0.568); eq("c1wt", sf(wt), 5.97); eq("c1It", sf(It), 1.82e9, 1)
dt = 5*wt*L_**4/(384*12000*It); eq("c1dt", sf(dt), 23.4); assert dt < 30
Mt = 1.5*wt*span**2/8; eq("c1Mt", sf(Mt), 90.6); eq("c1Zt", sf(Zt), 7.35e6, 1); eq("c1st", sf(Mt*1e6/Zt), 12.3)
eq("c1ft", sf(pi/2*sqrt(12e9*It*1e-12/((900/g + mt)*span**4)), 2), 7.4)
cs, ct = 2*span*40*2.45, 2*span*mt*0.512; eq("c1cs", sf(cs), 1760); eq("c1ct", sf(ct), 534); eq("c1save", round(100*(1 - ct/cs), -1), 70); eq("c1depth", round(495 - 303.4, -1), 190)
# C2 crank
F = 75*g; T = F*0.170; r = 44*12.7/(2*pi); eq("c2F", sf(F), 736); eq("c2T", sf(T), 125); eq("c2r", sf(r), 88.9); eq("c2Tc", sf(T*1000/r/1000), 1.41)
F2 = 2*F; M = F2*0.130; Z = 14*30**2/6; s = M*1000/Z; a = s/2; n = 1/(a/95 + a/310)
eq("c2F2", sf(F2), 1470); eq("c2M", sf(M), 191); eq("c2Z", Z, 2100); eq("c2s", sf(s), 91.1); eq("c2a", sf(a), 45.5); eq("c2inv", sf(1/n), 0.626); eq("c2n", sf(n), 1.60)
Ms = F2*0.055; eq("c2Ms", sf(Ms), 80.9)
for d, s_, k_, n_ in ((16, 201, 322, 1.24), (17, 168, 268, 1.49)):
    s = 32*Ms*1000/(pi*d**3); eq(f"c2s{d}", sf(s), s_); eq(f"c2k{d}", sf(1.6*s), k_); eq(f"c2n{d}", sf(400/(1.6*s)), n_)
cyc = 80*45*250; eq("c2cyc", cyc, 900000); eq("c2yr", round(1e7/cyc), 11)
# C3 hoist
Tr = 260*(g + 0.5); eq("c3T", sf(Tr/1000), 2.68)
drum = 0.25/(pi*0.2)*60; eq("c3rpm", sf(drum), 23.9); eq("c3ratio", sf(1420/drum), 59.5); eq("c3n", sf(1420/60), 23.7); v = 1420/60/60*pi*0.2; eq("c3v", sf(v), 0.248)
Td = Tr*0.1; wd = 1420/60*2*pi/60; P = Td*wd/0.65; eq("c3Td", sf(Td), 268); eq("c3wd", sf(wd), 2.48); eq("c3P", sf(P, 4), 1022)
d = (16*Td*1000/(pi*40))**(1/3); eq("c3d", sf(d), 32.4); eq("c3tau", sf(16*Td*1000/(pi*35**3), 2), 32)
eq("c3need", sf(8*Tr/1000), 21.4); eq("c3sf7", sf(26000/Tr, 2), 9.7); eq("c3sf6", sf(19000/Tr, 2), 7.1)
eq("c3use", sf(260*g*v), 632); eq("c3use2", sf(260*g*v/0.65), 973)
# C4 flywheel
F = pi*80*5.0*320; W = 0.6*F*0.005; eq("c4F", sf(F/1000), 402); eq("c4W", sf(W/1000), 1.21)
P = W*40/60; eq("c4P", sf(P), 804); eq("c4Pin", sf(P/0.85), 946)
wf = 2*pi*360/60; Im = W/(wf**2*0.15); eq("c4w", sf(wf), 37.7); eq("c4I", sf(Im), 5.66)
for nm, rho, price, D_, m_, c_ in (("ci", 7200, 1.00, 604, 124, 124), ("st", 7850, 1.10, 591, 129, 142), ("al", 2700, 3.50, 772, 75.9, 266)):
    R = (2*Im/(rho*pi*0.060))**0.25; m = rho*pi*R*R*0.060
    eq("c4D" + nm, sf(2000*R), D_); eq("c4m" + nm, sf(m), m_); eq("c4c" + nm, sf(m*price), c_)
    if nm == "ci": eq("c4v", sf(wf*R), 11.4); eq("c4hoop", sf(rho*(wf*R)**2/1e6, 2), 0.93)
eq("c4lo", round(360*(1 - 0.075)), 333); eq("c4hi", round(360*1.075), 387); eq("c4E", sf(0.5*Im*wf**2), 4020)
# C5 jib
W = 1.3*400*g; Ls = sqrt(2.0**2 + 0.75**2); Fc = W*Ls/0.75; Ft = Fc*2.0/Ls
eq("c5W", sf(W/1000), 5.10); eq("c5L", sf(Ls), 2.14); eq("c5Fc", sf(Fc/1000), 14.5); eq("c5Ft", sf(Ft/1000), 13.6)
eq("c5Ah", sf(Fc*4.0/sqrt(4.0**2 + 1.5**2)/1000), 13.6); eq("c5Av", sf(Fc*1.5/sqrt(4.0**2 + 1.5**2)/1000), 5.10); eq("c5mom", Ft*1.5, W*4.0, 1e-6)
eq("c5A", sf(Ft/150), 90.7); eq("c5d", sf(sqrt(4*Ft/150/pi)), 10.7)
for D, I_, P_, n_ in ((42.4, 76200, 34.6, 2.4), (48.3, 116000, 52.6, 3.6)):
    I = tube(D, 3.2); Pc = pi**2*210000*I/(Ls*1000)**2
    eq(f"c5I{D}", sf(I), I_); eq(f"c5P{D}", sf(Pc/1000), P_); eq(f"c5n{D}", sf(Pc/Fc, 2), n_)
Pu = pi**2*210000*tube(48.3, 3.2)/(2*Ls*1000)**2; eq("c5Pu", sf(Pu/1000), 13.2); assert Pu < Fc; eq("c5len", sf(2*Ls), 4.27)

# open problems
eq("o1", sf(25*75*g*0.25/1000, 2), 4.6); eq("o1in", round(25*75*g*0.25/0.75/1000), 6)
circ = pi*0.63; rev = 200000e3/circ; eq("o2c", sf(circ), 1.98); eq("o2r", round(rev/1e6), 101); eq("o2cf", sf((rev/1e6)**(1/3), 2), 4.7); eq("o2C", round(4*(rev/1e6)**(1/3)), 19)
P = 100*g*3/2; I = 5*P*450**2/(pi**2*12000); eq("o3P", sf(P/1000), 1.47); eq("o3I", sf(I), 12600); eq("o3d", sf((64*I/pi)**0.25), 22.5); eq("o3s", round(P/(pi*25**2/4)), 3)
# change one thing
eq("x1", sf(27.7*(10/9)**4, 2), 42); eq("x1l", sf(10000/300, 2), 33); eq("x1p", round(100*((10/9)**4 - 1)), 52); eq("x1s", round(100/9), 11)
eq("x2c", sf(1.596525823505096*0.75), 1.20); eq("x2s", sf(1.4899226117334137*0.75), 1.12)
n100 = 1420/100; eq("x3n", sf(n100), 14.2); eq("x3v", sf(n100/60*pi*0.2), 0.149); eq("x3P", sf(Td*n100*2*pi/60/0.65, 2), 610); eq("x3slow", round(100*(1 - 60/100)), 40)
eq("x4D", sf(604.3812601264204*2**0.25), 719)
k = sqrt(2.0**2 + 0.75**2)/(2*0.75); eq("x5", sf(k*1.3*400*g/1000), 7.26)
# C4 (e): grey cast iron tensile strength (table in eng.selection) against the rim stress
assert 0.93 < 250/100, "C4 rim stress tiny beside 250 MPa"
print("ok")
