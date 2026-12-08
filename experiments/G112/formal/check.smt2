(set-logic QF_NRA)
(declare-const a Real)(declare-const x Real)(declare-const y Real)(declare-const z Real)
(assert (= (+ (* a a) (* x x) (* y y) (* z z)) 1))
; Norm of the unnormalized bright quaternion; attenuation is scalar for all input colors.
(assert (not (= (+ (* (+ 1 a) (+ 1 a)) (* x x) (* y y) (* z z)) (* 2 (+ 1 a)))))
(check-sat-using (then (using-params simplify :som true) smt))
