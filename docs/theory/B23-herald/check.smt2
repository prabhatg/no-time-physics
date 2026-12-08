(set-logic QF_NRA)
; Two preparations of the same incoming packet, with success probabilities lo <= hi.
(declare-const lo Real)
(declare-const hi Real)
(declare-const q Real)
(declare-const p Real)
(assert (and (<= 0 lo hi 1) (<= 0 p 1)))
(define-fun gap () Real (/ (- hi lo) 2))
(define-fun mid () Real (/ (+ hi lo) 2))
(define-fun total () Real (+ (* p hi) (* (- 1 p) lo)))
(define-fun absval ((x Real)) Real (ite (< x 0) (- x) x))
; Look for ANY counterexample to the three claims in the note.
(assert (or
  (and (< (absval (- lo q)) gap) (< (absval (- hi q)) gap))
  (not (and (= (absval (- hi mid)) gap) (= (absval (- lo mid)) gap)))
  ; Avoid division at zero yield: total*(p_after-p_before) = p*(1-p)*(hi-lo).
  (not (= (- (* p hi) (* p total)) (* p (- 1 p) (- hi lo))))))
(check-sat)
