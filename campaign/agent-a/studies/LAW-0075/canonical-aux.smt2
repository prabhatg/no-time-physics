(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(declare-const k Real)
(declare-const h Real)
(declare-const p Real)
(declare-const q Real)
(declare-const x Real)
(declare-const u Real)
(declare-const d Real)
(declare-const j Real)
(declare-const ji Real)

; Midpoint work cancels between the link strain and both momenta.
(push)
(assert (= d (* h k u)))
(assert (= (* 2 (- u x)) (* h (- (* b (- q (/ d 2))) (* a (+ p (/ d 2)))))))
(assert (distinct (+ (* a (- (* (+ p d) (+ p d)) (* p p)))
                     (* b (- (* (- q d) (- q d)) (* q q)))
                     (* k (- (* (- (* 2 u) x) (- (* 2 u) x)) (* x x)))) 0))
(check-sat)
(pop)

; Local readout (X-JP/2) has the original antisymmetric bracket.
(push)
(assert (= ji (- j)))
(assert (distinct (/ (- j ji) 2) j))
(check-sat)
(pop)

; Sign-opposite hidden initial states can have the same energy and readout,
; while the two computed nonzero responses in the Lean witness are distinct.
(push)
(assert (= (/ -2 297) (/ 2 297)))
(check-sat)
(pop)

; Equal-weight gate and its conjugate map preserve the cross commutators.
(push)
(assert (or (distinct (+ 64 1 16) 81)
            (distinct (+ 1 64 16) 81)
            (distinct (+ 16 16 49) 81)
            (distinct (+ 8 8 (- 16)) 0)
            (distinct (+ (- 32) 4 28) 0)
            (distinct (+ (- 4) 32 (- 28)) 0)))
(check-sat)
(pop)
