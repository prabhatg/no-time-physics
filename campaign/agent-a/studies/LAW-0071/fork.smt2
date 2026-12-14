(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)

(define-fun x ((v Real) (w Real) (u Real)) Real (/ (+ (- v) (* 2 w) (* 2 u)) 3))
(define-fun y ((v Real) (w Real) (u Real)) Real (/ (+ (* 2 v) (* 2 w) (- u)) 3))
(define-fun z ((v Real) (w Real) (u Real)) Real (/ (+ (* 2 v) (- w) (* 2 u)) 3))
(define-fun square ((q Real)) Real (* q q))
(define-fun aa () Real (x a b c))
(define-fun bb () Real (y a b c))
(define-fun cc () Real (z a b c))

; The two maps differ by an output arm exchange. Both preserve both symmetric budgets.
(push)
(assert (or (distinct (+ aa bb cc) (+ a b c))
            (distinct (+ (square aa) (square bb) (square cc)) (+ (square a) (square b) (square c)))))
(check-sat)
(pop)

; Each is an involution.
(push)
(assert (or (distinct (x aa bb cc) a) (distinct (y aa bb cc) b) (distinct (z aa bb cc) c)
            (distinct (x aa cc bb) a) (distinct (z aa cc bb) b) (distinct (y aa cc bb) c)))
(check-sat)
(pop)

; At an asymmetric input the first component agrees while the two arm outcomes differ.
(push)
(assert (= a 9))
(assert (= b 3))
(assert (= c 0))
(assert (= aa (- 1)))
(assert (= bb 8))
(assert (= cc 5))
(assert (distinct bb cc))
(check-sat)
(pop)
