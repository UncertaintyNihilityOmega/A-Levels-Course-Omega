# checks/eng.problems2.py: recomputes every number in the chapter from the data in the questions
from math import pi, sqrt, exp, log, log10, tan, acos, isclose

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
g = 9.81

# worked example: air receiver
eq("eg wrong", sf(6.5*48/18), 17.3); p1 = 650 + 101; T1, T2 = 291.15, 321.15; p2 = p1*T2/T1
eq("eg p1", p1, 751); eq("eg p2", sf(p2), 828); eq("eg g", sf(p2 - 101), 727); assert p2 - 101 < 750; eq("eg margin", sf((750 - (p2 - 101))/100, 2), 0.23)
m = p1*1e3*0.20/(287*T1); eq("eg m", sf(m), 1.80); eq("eg Q", sf(m*718*30/1000), 38.7)
Tlift = T1*(750 + 101)/p1 - 273.15; eq("eg lift", round(Tlift), 57)

# set A
Vt = 15*3.3/10.1; Rt = 6.8*3.3/10.1; eq("a1v", sf(Vt), 4.90); eq("a1r", sf(Rt), 2.22); eq("a1l", sf(Vt*10/(10 + Rt)), 4.01)
eq("a2", sf(870*g*3.6/1000), 30.7); eq("a3", 16 - 11, 5); eq("a4A", sf(1.4*1.1), 1.54); eq("a4", sf(0.8*1.54*3/0.004), 924)
X = 1/(2*pi*400*4.7e-6); eq("a5X", sf(X), 84.7); eq("a5I", sf(12/X*1000), 142)
v = 0.45e-3/(pi*0.0125**2); eq("a6v", sf(v), 0.917); eq("a6Re", sf(1000*v*0.025/1e-3), 22900)
eq("a7R", 15*2.2, 33.0, 1e-9); eq("a7V", -15*0.25, -3.75)
eq("a8A", sf(pi*36), 113); eq("a8P", sf(0.5*1.2*pi*36*7.0**3*0.42/1000), 9.78)

# B1 compressor
T2s = 290*6**(0.4/1.4); T2a = 290 + (T2s - 290)/0.78; P = 0.045*1005*(T2a - 290)
eq("b1s", sf(T2s), 484); eq("b1a", sf(T2a), 539); eq("b1dT", sf(T2a - 290, 4), 248.5); eq("b1P", sf(P/1000), 11.2); eq("b1E", sf(P/1000*6/0.90), 74.9); eq("b1C", sf(T2a - 273.15), 265)
# B2 drain
fLD = 0.025*30/0.032; s = 1 + 3.5 + fLD; v = sqrt(2*g*4.2/s); Q = v*pi*0.032**2/4
eq("b2f", sf(fLD), 23.4); eq("b2s", sf(s), 27.9); eq("b2v", sf(v), 1.72); eq("b2Q", sf(Q), 1.38e-3, 1e-6); eq("b2Re", sf(1000*v*0.032/1e-3, 2), 55000); eq("b2i", sf(sqrt(2*g*4.2)), 9.08); assert v/sqrt(2*g*4.2) < 0.2
# B3 power factor
Pin = 3000/0.83; I1 = Pin/(230*0.72); t1, t2 = tan(acos(0.72)), tan(acos(0.95)); Qc = Pin*(t1 - t2); C = Qc/(2*pi*50*230**2); I2 = Pin/(230*0.95)
eq("b3P", sf(Pin, 4), 3614); eq("b3I", sf(I1), 21.8); eq("b3t1", sf(t1), 0.964); eq("b3t2", sf(t2), 0.329); eq("b3Q", sf(Qc, 4), 2296); eq("b3C", sf(C*1e6), 138); eq("b3I2", sf(I2), 16.5)
eq("b3l1", sf(I1**2*0.25), 119); eq("b3l2", sf(I2**2*0.25, 2), 68); eq("b3s", sf((I1**2 - I2**2)*0.25, 2), 51)
# B4 thermistor
R = 10000*exp(3950*(1/333.15 - 1/298.15)); V = 5*R/(4700 + R); I = 5/(4700 + R); Pt = I*I*R
eq("b4R", sf(R/1000), 2.49); eq("b4V", sf(V), 1.73); eq("b4n", int(V*1023/5), 353); eq("b4I", sf(I*1000), 0.696); eq("b4P", sf(Pt*1000), 1.20); eq("b4dT", sf(Pt*1000/2.0, 1), 0.6)
R61 = 10000*exp(3950*(1/334.15 - 1/298.15)); perK = V - 5*R61/(4700 + R61); eq("b4cnt", sf(5/1023/perK, 2), 0.12); eq("b4c5", round((Pt*1000/2.0)/(5/1023/perK)), 5)
# B4 comment: sensitivity, one count; (c) before rounding down
eq("b4raw", sf(V*1023/5, 4), 353.9); eq("b4dR", round(R - R61), 87); eq("b4dV", sf(perK*1000, 2), 40); eq("b4step", sf(5/1023*1000, 2), 4.9); eq("b4K", sf(4.9/40, 2), 0.12)
# B5 filter
eq("b5R", sf(1/(2*pi*2000*1e-8)/1000), 7.96); fb = 1/(2*pi*8200*1e-8); eq("b5fb", sf(fb/1000), 1.94)
G = lambda f: 1/sqrt(1 + (f/fb)**2); eq("b5g1", sf(G(1200)), 0.851); eq("b5d1", sf(20*log10(G(1200)), 2), -1.4); eq("b5g7", sf(G(7000)), 0.267); eq("b5d7", sf(20*log10(G(7000))), -11.5); eq("b5al", 8 - 7, 1)
eq("b5step", sf(5/1024*1000, 2), 4.9); eq("b5n", round(G(7000)/(5/1024)), 55); eq("b5left", sf(1.0*G(7000), 2), 0.27)
# B6 counter
eq("b6n", 540/36*60, 900); eq("b6c", 540*0.25, 135); res = 1/(36*0.25)*60; eq("b6r", sf(res), 6.67); eq("b6m", sf(255*res), 1700)
# B7 cabin
Wl, Wf = 4*9*5, 45*0.40*24; W = Wl + Wf; eq("b7l", Wl, 180); eq("b7f", Wf, 432); eq("b7W", W, 612)
eq("b7Ah", sf(W*2/(24*0.5*0.90)), 113); eq("b7P", sf(W/(3.0*0.75)), 272)
# B8 loop
Kp = 19/18; eq("b8K", sf(Kp), 1.06); eq("b8t", sf(0.36/20*1000), 18); eq("b8V", sf(100*Kp), 106); eq("b8e", sf(24/Kp, 2), 23); eq("b8ss", 18*24, 432); eq("b8time", sf(-0.36*log(1 - 77/432), 1), 0.07)

# C1 pumping
Qv = 0.30e-3
def pipe(D, H0=14, L=38):
    v = Qv/(pi*D*D/4); Re = 1000*v*D/1e-3; f = (-1.8*log10(6.9/Re))**-2; hf = (f*L/D + 6)*v*v/(2*g); H = H0 + hf; Pe = 1000*g*Qv*H/(0.45*0.70); E = Pe*900/0.30/3600; return v, Re, f, hf, H, Pe, E
v, Re, f, hf, H, Pe, E = pipe(0.025)
eq("c1v", sf(v), 0.611); eq("c1Re", sf(Re), 15300); eq("c1f", sf(f), 0.0276); eq("c1fL", sf(f*38/0.025), 41.9); eq("c1sum", sf(f*38/0.025 + 6), 47.9); eq("c1h", sf(hf, 2), 0.91); eq("c1H", sf(H), 14.9)
eq("c1hyd", sf(1000*g*Qv*H), 43.9); eq("c1Pe", sf(Pe), 139); eq("c1E", sf(E), 116); panel = E/(1.2*0.8*0.8); eq("c1pan", sf(panel), 151); assert 100 < panel < 175
ah = 3*E/(12*0.5); eq("c1ah", sf(ah, 2), 58); assert 45 < ah < 75
v2, Re2, f2, hf2, H2, Pe2, E2 = pipe(0.015)
eq("c1v2", sf(v2), 1.70); eq("c1f2", sf(f2), 0.0243); eq("c1h2", sf(hf2, 2), 9.9); eq("c1H2", sf(H2), 23.9); eq("c1P2", sf(Pe2), 223); eq("c1rise", round(100*(Pe2/Pe - 1), -1), 60); eq("c1pan2", sf(E2/0.768), 242); eq("c1ah2", sf(3*E2/6, 2), 93)
_, _, _, _, H20, P20, E20 = pipe(0.025, 20); eq("x1H", sf(H20), 20.9); eq("x1P", sf(P20), 195); eq("x1E", sf(E20), 163); eq("x1pan", sf(E20/0.768), 212); eq("x1ah", sf(3*E20/6, 2), 81)
# C2 house
R0 = 0.13 + 0.013/0.5 + 0.22/0.6 + 0.04; R1 = R0 + 0.090/0.040
eq("c2a", sf(0.013/0.5, 2), 0.026); eq("c2b", sf(0.22/0.6), 0.367); eq("c2R0", sf(R0), 0.563); eq("c2U0", sf(1/R0), 1.78); eq("c2R1", sf(R1), 2.81); eq("c2U1", sf(1/R1), 0.356)
other = 17*1.6 + 55*0.18 + 55*0.45 + 60; H0 = 92/R0 + other; H1 = 92/R1 + other
eq("c2wall1", round(92/R1), 33); assert 60 > 92/R1 > 17*1.6 > 55*0.45
eq("c2w", sf(92/R0, 4), 163.5); eq("c2win", sf(17*1.6), 27.2); eq("c2rf", sf(55*0.18), 9.9); eq("c2fl", 55*0.45, 24.75, 1e-9)
eq("c2H0", sf(H0), 285); eq("c2Q0", sf(H0*23/1000), 6.56); eq("c2H1", sf(H1), 155); eq("c2Q1", sf(H1*23/1000), 3.55)
E0, E1 = H0*2200*24/1e6, H1*2200*24/1e6; eq("c2E0", sf(E0), 15.1); eq("c2E1", sf(E1), 8.16)
for nm, fuel, price, co2, F_, C_, K_ in (("boil", E0/0.9, 7, 0.18, 16.7, 1170, 3.01), ("hp", E0/2.8, 27, 0.15, 5.38, 1450, 0.81), ("ins", E1/0.9, 7, 0.18, 9.07, 635, 1.63), ("both", E1/3.6, 27, 0.15, 2.27, 612, 0.34)):
    eq("c2F" + nm, sf(fuel), F_); eq("c2C" + nm, sf(fuel*price*10), C_); eq("c2K" + nm, sf(fuel*co2, 3 if co2*fuel > 1 else 2), K_)
assert 1 - (E0/2.8*0.15)/(E0/0.9*0.18) > 0.70; eq("c2up", sf(E0/2.8*270 - E0/0.9*70, 2), 280); assert H0*23/1000 > 6
eq("x2a", sf(E0/2.8*210), 1130); eq("x2r", sf(2.8/0.9, 2), 3.1); eq("x2r27", sf(27/7, 2), 3.9); eq("x2r21", 21/7, 3.0)
# C3 scale
M = 10*g*0.120; eq("c3M", sf(M), 11.8)
for t, s_, n_ in ((4, 221, 1.18), (5, 141, 1.84)):
    Z = 20*t*t/6; s = M*1000/Z; eq(f"c3s{t}", sf(s), s_); eq(f"c3n{t}", sf(260/s), n_)
eq("c3Z", sf(20*25/6), 83.3); s = M*1000/(20*25/6); eps = s/70000; Vb = 5*2.1*eps/2
eq("c3eps", sf(eps*1e6), 2020); eq("c3V", sf(Vb*1000), 10.6); eq("c3G", sf(4.5/Vb), 425); eq("c3Rg", sf(50000/(4.5/Vb - 1)), 118)
Gn = 1 + 50000/120; Vo = Vb*Gn; eq("c3Gn", sf(Gn), 418); eq("c3Vo", sf(Vo), 4.43); assert Vo < 5
per = Vo/10000; eq("c3per", sf(per*1000), 0.443)
for n, step, gr in ((12, 1.22, 2.8), (14, 0.305, 0.69)):
    eq(f"c3st{n}", sf(5/2**n*1000), step); eq(f"c3g{n}", sf(5/2**n/per, 2), gr)
eq("c3I", round(20*5**3/12), 208)
eq("c3mvv", sf(Vb*1000/5, 1), 2); eq("c3tip", sf(10*g*120**3/(3*70000*20*125/12), 2), 3.9); eq("x3", sf(Vb*1000/2, 2), 5.3); eq("x3g", round(2*4.5/Vb, -1), 850)
# C4 supply
lo = 0.9*15*sqrt(2) - 1.4; dv = lo - 14; C = 0.60/(100*dv); hi = 1.1*15*sqrt(2) - 1.4; rip = 0.60/(100*2200e-6); avg = hi - rip/2; P = (avg - 12)*0.60
eq("c4lo", sf(lo), 17.7); eq("c4dv", sf(dv), 3.69); eq("c4C", sf(C*1e6), 1630); eq("c4b", 2200*0.8, 1760); assert 1000e-6 < C < 2200*0.8e-6
eq("c4hi", sf(hi), 21.9); eq("c4rip", sf(rip), 2.73); eq("c4avg", sf(avg), 20.6); eq("c4P", sf(P), 5.14)
tot = (110 - 45)/P; eq("c4tot", sf(tot), 12.6); eq("c4sa", sf(tot - 4.5, 2), 8.1); eq("c4tj", sf(45 + P*10.5, 2), 99); eq("c4eff", sf(12/avg, 2), 0.58); trough = lo - 0.60/(100*1760e-6); eq("c4tr", sf(trough), 14.3); assert trough > 14
P1 = (hi - 1.0/(100*2200e-6)/2 - 12)*1.0; eq("x4P", sf(P1, 2), 7.7); eq("x4sa", sf(65/P1 - 4.5, 2), 4.0); assert 65/P1 - 4.5 < 4.0; eq("x4tj", sf(45 + P1*10.5), 125); eq("x4tr", sf(lo - 1.0/(100*1760e-6)), 12.0)
# C5 tank
mc = 60*4180; tau = mc/6.5; eq("c5mc", mc, 250800); eq("c5tau", sf(tau), 38600); eq("c5h", sf(tau/3600), 10.7); eq("c5P", sf(6.5*27), 176)
Kp = 26*6.5; eq("c5K", Kp, 169); tcl = tau/27; eq("c5tcl", sf(tcl), 1430); eq("c5min", round(tcl/60), 24)
eq("c5e", sf(1500/Kp, 2), 8.9); Tsw = 45 - 1500/Kp; eq("c5T", sf(Tsw), 36.1); eq("c5rise", sf(1500/6.5, 4), 230.8)
t = -tau*log(1 - (Tsw - 18)/(1500/6.5)); eq("c5t", sf(t), 3160); eq("c5tm", round(t/60), 53)
eq("c5off", sf(mc/175.5), 1430); eq("c5on", sf(mc/(1500 - 175.5)), 189); eq("c5net", sf(1500 - 175.5), 1320); eq("c5cyc", round((mc/175.5 + mc/(1500 - 175.5))/60), 27)
eq("x5P", round(3.25*27), 88); eq("x5tau", round(mc/3.25/3600), 21); eq("x5cyc", round((mc/(3.25*27) + mc/(1500 - 3.25*27))/60, -1), 50)
# open problems
q = 56*4180*30; eq("o1", sf(q/1e6, 2), 7.0); eq("o1y", sf(4*365*q/1e9), 10.3); eq("o1k", sf(4*365*q/3.6e6, 2), 2800)
P = 0.6*1000*g*0.03*5; eq("o2", sf(P/1000, 1), 0.9); eq("o2y", sf(P*8760*0.5/1e6, 2), 3.9); eq("o2q", 1.0*0.15*0.4, 0.06)
raw = 1920*1080*24*15; eq("o3r", sf(raw/1e6), 746); eq("o3c", sf(raw/100/1e6, 2), 7.5); eq("o3w", sf(raw/100*604800/8/1e9, 2), 560)
eq("x6", round(18 + 1500/6.5), 249); eq("x6k", round(6.56/2.2), 3)
assert hf < 14.9/10, "friction under a tenth"; assert 92/R0 > 0.5*H0, "walls over half"
print("ok")
