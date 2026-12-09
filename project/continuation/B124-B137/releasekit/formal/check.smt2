(set-logic QF_NRA)
; x,z components of the rotation axis (y=0); c=cos angle and s=sin angle.
; The polynomial identity holds even for unconstrained real c,s,u,w.
(declare-const c Real)
(declare-const s Real)
(declare-const u Real)
(declare-const w Real)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(define-fun rx ((w Real) (x Real) (y Real) (z Real)) Real
 (+ (* c x) (- (* s w y)) (* (- 1 c) u (+ (* u x) (* w z)))))
(define-fun ry ((w Real) (x Real) (y Real) (z Real)) Real
 (+ (* c y) (* s (- (* w x) (* u z)))))
(define-fun rz ((w Real) (x Real) (y Real) (z Real)) Real
 (+ (* c z) (* s u y) (* (- 1 c) w (+ (* u x) (* w z)))))
(push)
(assert (or (distinct (rx (- w) (- x) y z) (- (rx w x y z)))
            (distinct (ry (- w) (- x) y z) (ry w x y z))
            (distinct (rz (- w) (- x) y z) (rz w x y z))))
(check-sat-using (then (using-params simplify :som true) smt))
(pop)

; Decimal bounds conservatively enclose the independently simulated witness readings.
; Show that no common estimate t can lie within 0.01 of both inputs.
(declare-const low Real)
(declare-const high Real)
(declare-const t Real)
(push)
(assert (<= low (- (/ 195 1000))))
(assert (>= high (- (/ 31 1000))))
(assert (and (<= (- t low) (/ 1 100)) (<= (- low t) (/ 1 100))
             (<= (- t high) (/ 1 100)) (<= (- high t) (/ 1 100))))
(check-sat)
(pop)

; Twice the oriented phase-space action contributed by one edge from (X,P)
; with signed displacement (dX,dP). a,b are the signed horizontal/vertical kicks.
(declare-const a Real)
(declare-const b Real)
(define-fun edge ((q Real) (p Real) (dq Real) (dp Real)) Real (- (* q dp) (* p dq)))
(define-fun plusAction2 () Real
 (+ (edge 0 0 a 0) (edge a 0 0 b) (edge a b (- a) 0) (edge 0 b 0 (- b))))
(define-fun minusAction2 () Real
 (+ (edge 0 0 0 b) (edge 0 b a 0) (edge a b 0 (- b)) (edge a 0 (- a) 0)))
(push)
(assert (> a 0))
(assert (> b 0))
(assert (or (distinct plusAction2 (* 2 a b))
            (distinct minusAction2 (- plusAction2))
            (= plusAction2 minusAction2)))
(check-sat-using (then (using-params simplify :som true) qfnra-nlsat))
(pop)
