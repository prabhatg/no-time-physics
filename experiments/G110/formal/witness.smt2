(set-logic QF_NRA)
(declare-const a Real)(declare-const l Real)(declare-const h Real)(declare-const t Real)
(assert (= (* a l) 1))(assert (not (= (* l h a t) (* h t))))(check-sat)
