(set-logic QF_NRA)
(declare-const t Real)
(declare-const w Real)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const cap Real)
(declare-const x Real)
(declare-const y Real)
(define-fun beta () Real (- 1 (/ (* t t w) 4)))
(define-fun aa () Real (- 1 (/ (* t t w) 2)))
(define-fun bb () Real (* t beta))
(define-fun cc () Real (* -1 t w))

; The local canonical scalar map has unit symplectic determinant.
(push)
(assert (distinct (- (* aa aa) (* bb cc)) 1))
(check-sat)
(pop)

; The same map preserves the shadow metric diag(w,beta), including cross term.
(push)
(assert (or
  (distinct (+ (* w aa aa) (* beta cc cc)) w)
  (distinct (+ (* w bb bb) (* beta aa aa)) beta)
  (distinct (+ (* w aa bb) (* beta cc aa)) 0)))
(check-sat)
(pop)

; Nonzero stable modes do change the physical energy of a pure momentum kick.
(push)
(assert (> t 0))
(assert (> w 0))
(assert (> beta 0))
(assert (= (+ (* w bb bb) (* aa aa)) 1))
(check-sat)
(pop)

; Physical energy and the canonical determinant force the oscillator form.
(push)
(assert (> w 0))
(assert (= (+ (* w a a) (* c c)) w))
(assert (= (+ (* w a b) (* c d)) 0))
(assert (= (+ (* w b b) (* d d)) 1))
(assert (= (- (* a d) (* b c)) 1))
(assert (or (distinct d a) (distinct c (* -1 w b))))
(check-sat)
(pop)

; From this form the canonical condition reduces to a^2+w*b^2=1.
(push)
(assert (= d a))
(assert (= c (* -1 w b)))
(assert (= (- (* a d) (* b c)) 1))
(assert (distinct (+ (* a a) (* w b b)) 1))
(check-sat)
(pop)

; Explicit sequence approaching the midpoint eigenvalue pole beats any cap.
(push)
(assert (> cap 0))
(assert (= (* x (+ cap 2)) (+ cap 1)))
(assert (= (* y (- 1 x)) (+ 1 x)))
(assert (<= y cap))
(check-sat)
(pop)
