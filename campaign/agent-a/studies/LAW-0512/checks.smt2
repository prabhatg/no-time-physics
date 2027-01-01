; two
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (+ a b) 1) (= (+ a c) 1) (distinct b c))) (check-sat)
; cycle
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (+ a b c) 1) (= (+ a d e) 1) (distinct (- d b) (- c e)))) (check-sat)
; missing
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (>= b 0) (= (- a b) c) (or (> c (+ a b)) (< c (- (+ a b)))))) (check-sat)
; route
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 0) (= c 1) (= d 0) (= (- a b) (- c d)))) (check-sat)
; det-ratio
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (= (* c a) (* d b)) (distinct (* c a a) (* a d b)))) (check-sat)
; mask
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (* (- (* a a) 1) (- 1)) (* 2 a a)) (+ 1 (* a a))))) (check-sat)
; gram
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (>= b 0) (>= c 0) (> (* 27 a b c) (^ (+ a b c) 3)))) (check-sat)
; peak
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct a 0) (<= (+ (* 12 (^ a 2)) (* (- 3) (^ a 4)) (^ a 6)) 0))) (check-sat)
; cofactor
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (- (+ (^ (+ (- (* a c) (* b d)) e) 2) (^ (+ (* a d) (* b c) f) 2)) (+ (^ (+ (* a c) (* b d) e) 2) (^ (- (- (* b c) (* a d)) f) 2))) (* (- 4) b (- (* d e) (* c f)))))) (check-sat)
; sink
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (= (* a b) c) (distinct (* (+ 1 b) a) (+ a c)))) (check-sat)
; realInput
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 1) (= c 0.5) (= d 0) (= e 0) (= f (- 0.5)) (= (+ a b (* 2 d)) (+ a b (* 2 e))) (distinct c f) (<= (* c c) (* a b)) (<= (* f f) (* a b)))) (check-sat)
; suppress
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (> c 0) (= (* a (+ 1 b)) c) (>= a c))) (check-sat)
; survival
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (<= b (* 1.0335 a)) (= (* c c a) b) (>= c 1.017))) (check-sat)
; ladder
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 69.52 a) 72.30) (<= a 1.039))) (check-sat)
; loss-contrast
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= (* a b) 0) (distinct b 0) (= b 1))) (check-sat)
; cycle-3-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (= (mod (+ a 0) 3) 0) (distinct (+ a 0) 0))) (check-sat)
; cycle-3-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (= (mod (+ a b 0) 3) 0) (distinct (+ a b 0) 0))) (check-sat)
; cycle-3-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (= (mod (+ a b c 0) 3) 0) (distinct (+ a b c 0) 0) (= a 1) (= b 1) (= c 1))) (check-sat)
; strobe-3-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 0))) (check-sat)
; strobe-3-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 1))) (check-sat)
; strobe-3-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 2))) (check-sat)
; strobe-3-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 3))) (check-sat)
; strobe-3-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 4))) (check-sat)
; strobe-3-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 5))) (check-sat)
; strobe-3-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 6))) (check-sat)
; strobe-3-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 7))) (check-sat)
; strobe-3-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 8))) (check-sat)
; strobe-3-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 3) (<= (+ c (* 2 a) (* 4 b)) 9) (= a 1) (= b 1))) (check-sat)
; cycle-4-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (= (mod (+ a 0) 4) 0) (distinct (+ a 0) 0))) (check-sat)
; cycle-4-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (= (mod (+ a b 0) 4) 0) (distinct (+ a b 0) 0))) (check-sat)
; cycle-4-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (= (mod (+ a b c 0) 4) 0) (distinct (+ a b c 0) 0))) (check-sat)
; cycle-4-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (= (mod (+ a b c d 0) 4) 0) (distinct (+ a b c d 0) 0) (= a 1) (= b 1) (= c 1) (= d 1))) (check-sat)
; strobe-4-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 0))) (check-sat)
; strobe-4-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 1))) (check-sat)
; strobe-4-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 2))) (check-sat)
; strobe-4-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 3))) (check-sat)
; strobe-4-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 4))) (check-sat)
; strobe-4-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 5))) (check-sat)
; strobe-4-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 6))) (check-sat)
; strobe-4-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 7))) (check-sat)
; strobe-4-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 8))) (check-sat)
; strobe-4-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 9))) (check-sat)
; strobe-4-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 4) (<= (+ c (* 2 a) (* 4 b)) 10) (= a 1) (= b 1))) (check-sat)
; cycle-5-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (= (mod (+ a 0) 5) 0) (distinct (+ a 0) 0))) (check-sat)
; cycle-5-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (= (mod (+ a b 0) 5) 0) (distinct (+ a b 0) 0))) (check-sat)
; cycle-5-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (= (mod (+ a b c 0) 5) 0) (distinct (+ a b c 0) 0))) (check-sat)
; cycle-5-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (= (mod (+ a b c d 0) 5) 0) (distinct (+ a b c d 0) 0))) (check-sat)
; cycle-5-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (= (mod (+ a b c d e 0) 5) 0) (distinct (+ a b c d e 0) 0) (= a 1) (= b 1) (= c 1) (= d 1) (= e 1))) (check-sat)
; strobe-5-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 0))) (check-sat)
; strobe-5-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 1))) (check-sat)
; strobe-5-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 2))) (check-sat)
; strobe-5-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 3))) (check-sat)
; strobe-5-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 4))) (check-sat)
; strobe-5-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 5))) (check-sat)
; strobe-5-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 6))) (check-sat)
; strobe-5-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 7))) (check-sat)
; strobe-5-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 8))) (check-sat)
; strobe-5-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 9))) (check-sat)
; strobe-5-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 10))) (check-sat)
; strobe-5-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 5) (<= (+ c (* 2 a) (* 4 b)) 11) (= a 1) (= b 1))) (check-sat)
; cycle-6-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (= (mod (+ a 0) 6) 0) (distinct (+ a 0) 0))) (check-sat)
; cycle-6-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (= (mod (+ a b 0) 6) 0) (distinct (+ a b 0) 0))) (check-sat)
; cycle-6-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (= (mod (+ a b c 0) 6) 0) (distinct (+ a b c 0) 0))) (check-sat)
; cycle-6-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (= (mod (+ a b c d 0) 6) 0) (distinct (+ a b c d 0) 0))) (check-sat)
; cycle-6-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (= (mod (+ a b c d e 0) 6) 0) (distinct (+ a b c d e 0) 0))) (check-sat)
; cycle-6-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (= (mod (+ a b c d e f 0) 6) 0) (distinct (+ a b c d e f 0) 0) (= a 1) (= b 1) (= c 1) (= d 1) (= e 1) (= f 1))) (check-sat)
; strobe-6-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 0))) (check-sat)
; strobe-6-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 1))) (check-sat)
; strobe-6-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 2))) (check-sat)
; strobe-6-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 3))) (check-sat)
; strobe-6-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 4))) (check-sat)
; strobe-6-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 5))) (check-sat)
; strobe-6-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 6))) (check-sat)
; strobe-6-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 7))) (check-sat)
; strobe-6-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 8))) (check-sat)
; strobe-6-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 9))) (check-sat)
; strobe-6-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 10))) (check-sat)
; strobe-6-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 11))) (check-sat)
; strobe-6-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 6) (<= (+ c (* 2 a) (* 4 b)) 12) (= a 1) (= b 1))) (check-sat)
; cycle-7-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (= (mod (+ a 0) 7) 0) (distinct (+ a 0) 0))) (check-sat)
; cycle-7-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (= (mod (+ a b 0) 7) 0) (distinct (+ a b 0) 0))) (check-sat)
; cycle-7-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (= (mod (+ a b c 0) 7) 0) (distinct (+ a b c 0) 0))) (check-sat)
; cycle-7-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (= (mod (+ a b c d 0) 7) 0) (distinct (+ a b c d 0) 0))) (check-sat)
; cycle-7-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (= (mod (+ a b c d e 0) 7) 0) (distinct (+ a b c d e 0) 0))) (check-sat)
; cycle-7-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (= (mod (+ a b c d e f 0) 7) 0) (distinct (+ a b c d e f 0) 0))) (check-sat)
; cycle-7-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (<= (- 1) g) (<= g 1) (= (mod (+ a b c d e f g 0) 7) 0) (distinct (+ a b c d e f g 0) 0) (= a 1) (= b 1) (= c 1) (= d 1) (= e 1) (= f 1) (= g 1))) (check-sat)
; strobe-7-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 0))) (check-sat)
; strobe-7-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 1))) (check-sat)
; strobe-7-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 2))) (check-sat)
; strobe-7-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 3))) (check-sat)
; strobe-7-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 4))) (check-sat)
; strobe-7-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 5))) (check-sat)
; strobe-7-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 6))) (check-sat)
; strobe-7-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 7))) (check-sat)
; strobe-7-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 8))) (check-sat)
; strobe-7-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 9))) (check-sat)
; strobe-7-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 10))) (check-sat)
; strobe-7-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 11))) (check-sat)
; strobe-7-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 12))) (check-sat)
; strobe-7-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 7) (<= (+ c (* 2 a) (* 4 b)) 13) (= a 1) (= b 1))) (check-sat)
; cycle-8-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (= (mod (+ a 0) 8) 0) (distinct (+ a 0) 0))) (check-sat)
; cycle-8-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (= (mod (+ a b 0) 8) 0) (distinct (+ a b 0) 0))) (check-sat)
; cycle-8-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (= (mod (+ a b c 0) 8) 0) (distinct (+ a b c 0) 0))) (check-sat)
; cycle-8-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (= (mod (+ a b c d 0) 8) 0) (distinct (+ a b c d 0) 0))) (check-sat)
; cycle-8-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (= (mod (+ a b c d e 0) 8) 0) (distinct (+ a b c d e 0) 0))) (check-sat)
; cycle-8-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (= (mod (+ a b c d e f 0) 8) 0) (distinct (+ a b c d e f 0) 0))) (check-sat)
; cycle-8-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (<= (- 1) g) (<= g 1) (= (mod (+ a b c d e f g 0) 8) 0) (distinct (+ a b c d e f g 0) 0))) (check-sat)
; cycle-8-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (<= (- 1) g) (<= g 1) (<= (- 1) h) (<= h 1) (= (mod (+ a b c d e f g h 0) 8) 0) (distinct (+ a b c d e f g h 0) 0) (= a 1) (= b 1) (= c 1) (= d 1) (= e 1) (= f 1) (= g 1) (= h 1))) (check-sat)
; strobe-8-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 0))) (check-sat)
; strobe-8-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 1))) (check-sat)
; strobe-8-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 2))) (check-sat)
; strobe-8-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 3))) (check-sat)
; strobe-8-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 4))) (check-sat)
; strobe-8-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 5))) (check-sat)
; strobe-8-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 6))) (check-sat)
; strobe-8-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 7))) (check-sat)
; strobe-8-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 8))) (check-sat)
; strobe-8-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 9))) (check-sat)
; strobe-8-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 10))) (check-sat)
; strobe-8-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 11))) (check-sat)
; strobe-8-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 12))) (check-sat)
; strobe-8-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 13))) (check-sat)
; strobe-8-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 8) (<= (+ c (* 2 a) (* 4 b)) 14) (= a 1) (= b 1))) (check-sat)
; cycle-9-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (= (mod (+ a 0) 9) 0) (distinct (+ a 0) 0))) (check-sat)
; cycle-9-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (= (mod (+ a b 0) 9) 0) (distinct (+ a b 0) 0))) (check-sat)
; cycle-9-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (= (mod (+ a b c 0) 9) 0) (distinct (+ a b c 0) 0))) (check-sat)
; cycle-9-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (= (mod (+ a b c d 0) 9) 0) (distinct (+ a b c d 0) 0))) (check-sat)
; cycle-9-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (= (mod (+ a b c d e 0) 9) 0) (distinct (+ a b c d e 0) 0))) (check-sat)
; cycle-9-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (= (mod (+ a b c d e f 0) 9) 0) (distinct (+ a b c d e f 0) 0))) (check-sat)
; cycle-9-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (<= (- 1) g) (<= g 1) (= (mod (+ a b c d e f g 0) 9) 0) (distinct (+ a b c d e f g 0) 0))) (check-sat)
; cycle-9-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (<= (- 1) g) (<= g 1) (<= (- 1) h) (<= h 1) (= (mod (+ a b c d e f g h 0) 9) 0) (distinct (+ a b c d e f g h 0) 0))) (check-sat)
; cycle-9-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (<= (- 1) a) (<= a 1) (<= (- 1) b) (<= b 1) (<= (- 1) c) (<= c 1) (<= (- 1) d) (<= d 1) (<= (- 1) e) (<= e 1) (<= (- 1) f) (<= f 1) (<= (- 1) g) (<= g 1) (<= (- 1) h) (<= h 1) (<= (- 1) i) (<= i 1) (= (mod (+ a b c d e f g h i 0) 9) 0) (distinct (+ a b c d e f g h i 0) 0) (= a 1) (= b 1) (= c 1) (= d 1) (= e 1) (= f 1) (= g 1) (= h 1) (= i 1))) (check-sat)
; strobe-9-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 0))) (check-sat)
; strobe-9-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 1))) (check-sat)
; strobe-9-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 2))) (check-sat)
; strobe-9-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 3))) (check-sat)
; strobe-9-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 4))) (check-sat)
; strobe-9-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 5))) (check-sat)
; strobe-9-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 6))) (check-sat)
; strobe-9-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 7))) (check-sat)
; strobe-9-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 8))) (check-sat)
; strobe-9-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 9))) (check-sat)
; strobe-9-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 10))) (check-sat)
; strobe-9-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 11))) (check-sat)
; strobe-9-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 12))) (check-sat)
; strobe-9-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 13))) (check-sat)
; strobe-9-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 14))) (check-sat)
; strobe-9-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2) (>= c 9) (<= (+ c (* 2 a) (* 4 b)) 15) (= a 1) (= b 1))) (check-sat)
; orientation-000
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 0) (= c 0) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-001
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 0) (= c 1) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-002
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 0) (= c 2) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-003
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 0) (= c 3) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-010
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 1) (= c 0) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-011
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 1) (= c 1) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-012
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 1) (= c 2) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-013
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 1) (= c 3) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-020
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 2) (= c 0) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-021
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 2) (= c 1) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-022
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 2) (= c 2) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-023
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 2) (= c 3) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-030
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 3) (= c 0) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-031
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 3) (= c 1) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-032
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 3) (= c 2) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-033
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 3) (= c 3) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-100
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 0) (= c 0) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-101
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 0) (= c 1) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-102
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 0) (= c 2) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-103
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 0) (= c 3) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-110
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 1) (= c 0) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-111
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 1) (= c 1) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-112
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 1) (= c 2) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-113
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 1) (= c 3) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-120
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 2) (= c 0) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-121
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 2) (= c 1) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-122
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 2) (= c 2) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-123
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 2) (= c 3) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-130
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 3) (= c 0) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-131
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 3) (= c 1) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-132
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 3) (= c 2) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-133
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b 3) (= c 3) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-200
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 0) (= c 0) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-201
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 0) (= c 1) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-202
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 0) (= c 2) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-203
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 0) (= c 3) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-210
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 1) (= c 0) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-211
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 1) (= c 1) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-212
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 1) (= c 2) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-213
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 1) (= c 3) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-220
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 2) (= c 0) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-221
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 2) (= c 1) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-222
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 2) (= c 2) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-223
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 2) (= c 3) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-230
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 3) (= c 0) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-231
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 3) (= c 1) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-232
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 3) (= c 2) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-233
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b 3) (= c 3) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-300
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 0) (= c 0) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-301
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 0) (= c 1) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-302
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 0) (= c 2) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-303
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 0) (= c 3) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-310
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 1) (= c 0) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-311
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 1) (= c 1) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-312
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 1) (= c 2) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-313
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 1) (= c 3) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-320
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 2) (= c 0) (= (mod (+ a b c) 4) 3))) (check-sat)
; orientation-321
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 2) (= c 1) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-322
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 2) (= c 2) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-323
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 2) (= c 3) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-330
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 3) (= c 0) (= (mod (+ a b c) 4) 2))) (check-sat)
; orientation-331
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 3) (= c 1) (= (mod (+ a b c) 4) 1))) (check-sat)
; orientation-332
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 3) (= c 2) (= (mod (+ a b c) 4) 0))) (check-sat)
; orientation-333
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b 3) (= c 3) (= (mod (+ a b c) 4) 3))) (check-sat)
