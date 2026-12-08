(set-logic QF_NRA)
(declare-const x Real)(declare-const y Real)(declare-const z Real)(declare-const k Real)
(assert (= y (* k x)))(assert (= z (* k y)))(assert (not (= z (* k k x))))
(check-sat)
