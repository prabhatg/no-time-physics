(set-logic QF_NRA)
; e=E_inf in units J. Attractive pole below free band for every positive contact.
(declare-const e Real)(declare-const u Real)(declare-const j Real)
(assert (and (> u 0) (> j 0) (< e 0) (= (* e e) (+ (* u u) (* 16 j j)))))
(assert (>= e (* (- 4) j)))(check-sat)
