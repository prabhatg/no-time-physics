; positive-current
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (<= (* b b) (* 2 a c)) (<= c d) (> (* b b) (* 2 a d)))) (check-sat)
; weight
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (>= b 0) (>= c 0) (or (= a 0) (>= a b)) (< (* a a c) (* b a c)))) (check-sat)
; leak
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (>= e 0) (<= (* a b) c) (<= c (* e d)) (<= d f) (> (* a b) (* e f)))) (check-sat)
; zero-pair
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 1) (= c 1) (<= (* a a) (* b c)))) (check-sat)
; wilson
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (>= b 0) (>= c 0) (> (+ a b c) 0) (<= (+ a b c (* a b) (* a c) (* b c)) 0))) (check-sat)
; scalar-gap
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (<= a 0.05) (>= a 0) (or (< (- 0.5 a) 0.45) (< (- 1 (* 8 a)) 0.45)))) (check-sat)
; residue-factor
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (= (* c (+ a b)) a) (>= c 1))) (check-sat)
; renormalization
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a b) (* c d d)) (= e (* c d)) (distinct (* e e) (* a b c)))) (check-sat)
; response
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 0.01) (<= b 1.01) (>= b (- 1.01)) (>= (+ (/ (* b b) 3) (/ a 4)) 0.343))) (check-sat)
; passive
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (<= b a) (= b (* c c a)) (> c 1))) (check-sat)
; loss
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 1.04) (> b 0.925) (<= (* a a b) 1))) (check-sat)
; regeneration
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 625 676)) (= b 1) (= c (/ 26 25)) (= b (* a c c)))) (check-sat)
; landau
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (>= b 1) (<= (* 2 b a a a) 0))) (check-sat)
; power
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (> a 0) (= b (* 4 a)) (= (* 2 a) (* 2 b)))) (check-sat)
; walk-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= b 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (or (= a 4) (= b 4)))) (check-sat)
; walk-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= c 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (>= c 0) (<= c 4) (or (= b (+ 1 c)) (= c (+ 1 b)) (and (= b 4) (= c 4))) (or (= a 4) (= b 4) (= c 4)))) (check-sat)
; walk-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= d 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (>= c 0) (<= c 4) (or (= b (+ 1 c)) (= c (+ 1 b)) (and (= b 4) (= c 4))) (>= d 0) (<= d 4) (or (= c (+ 1 d)) (= d (+ 1 c)) (and (= c 4) (= d 4))) (or (= a 4) (= b 4) (= c 4) (= d 4)))) (check-sat)
; walk-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= e 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (>= c 0) (<= c 4) (or (= b (+ 1 c)) (= c (+ 1 b)) (and (= b 4) (= c 4))) (>= d 0) (<= d 4) (or (= c (+ 1 d)) (= d (+ 1 c)) (and (= c 4) (= d 4))) (>= e 0) (<= e 4) (or (= d (+ 1 e)) (= e (+ 1 d)) (and (= d 4) (= e 4))) (or (= a 4) (= b 4) (= c 4) (= d 4) (= e 4)))) (check-sat)
; walk-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= f 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (>= c 0) (<= c 4) (or (= b (+ 1 c)) (= c (+ 1 b)) (and (= b 4) (= c 4))) (>= d 0) (<= d 4) (or (= c (+ 1 d)) (= d (+ 1 c)) (and (= c 4) (= d 4))) (>= e 0) (<= e 4) (or (= d (+ 1 e)) (= e (+ 1 d)) (and (= d 4) (= e 4))) (>= f 0) (<= f 4) (or (= e (+ 1 f)) (= f (+ 1 e)) (and (= e 4) (= f 4))) (or (= a 4) (= b 4) (= c 4) (= d 4) (= e 4) (= f 4)))) (check-sat)
; walk-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= g 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (>= c 0) (<= c 4) (or (= b (+ 1 c)) (= c (+ 1 b)) (and (= b 4) (= c 4))) (>= d 0) (<= d 4) (or (= c (+ 1 d)) (= d (+ 1 c)) (and (= c 4) (= d 4))) (>= e 0) (<= e 4) (or (= d (+ 1 e)) (= e (+ 1 d)) (and (= d 4) (= e 4))) (>= f 0) (<= f 4) (or (= e (+ 1 f)) (= f (+ 1 e)) (and (= e 4) (= f 4))) (>= g 0) (<= g 4) (or (= f (+ 1 g)) (= g (+ 1 f)) (and (= f 4) (= g 4))) (or (= a 4) (= b 4) (= c 4) (= d 4) (= e 4) (= f 4) (= g 4)))) (check-sat)
; walk-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= h 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (>= c 0) (<= c 4) (or (= b (+ 1 c)) (= c (+ 1 b)) (and (= b 4) (= c 4))) (>= d 0) (<= d 4) (or (= c (+ 1 d)) (= d (+ 1 c)) (and (= c 4) (= d 4))) (>= e 0) (<= e 4) (or (= d (+ 1 e)) (= e (+ 1 d)) (and (= d 4) (= e 4))) (>= f 0) (<= f 4) (or (= e (+ 1 f)) (= f (+ 1 e)) (and (= e 4) (= f 4))) (>= g 0) (<= g 4) (or (= f (+ 1 g)) (= g (+ 1 f)) (and (= f 4) (= g 4))) (>= h 0) (<= h 4) (or (= g (+ 1 h)) (= h (+ 1 g)) (and (= g 4) (= h 4))) (or (= a 4) (= b 4) (= c 4) (= d 4) (= e 4) (= f 4) (= g 4) (= h 4)))) (check-sat)
; walk-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= i 0) (>= b 0) (<= b 4) (or (= a (+ 1 b)) (= b (+ 1 a)) (and (= a 4) (= b 4))) (>= c 0) (<= c 4) (or (= b (+ 1 c)) (= c (+ 1 b)) (and (= b 4) (= c 4))) (>= d 0) (<= d 4) (or (= c (+ 1 d)) (= d (+ 1 c)) (and (= c 4) (= d 4))) (>= e 0) (<= e 4) (or (= d (+ 1 e)) (= e (+ 1 d)) (and (= d 4) (= e 4))) (>= f 0) (<= f 4) (or (= e (+ 1 f)) (= f (+ 1 e)) (and (= e 4) (= f 4))) (>= g 0) (<= g 4) (or (= f (+ 1 g)) (= g (+ 1 f)) (and (= f 4) (= g 4))) (>= h 0) (<= h 4) (or (= g (+ 1 h)) (= h (+ 1 g)) (and (= g 4) (= h 4))) (>= i 0) (<= i 4) (or (= h (+ 1 i)) (= i (+ 1 h)) (and (= h 4) (= i 4))) (or (= a 4) (= b 4) (= c 4) (= d 4) (= e 4) (= f 4) (= g 4) (= h 4) (= i 4)))) (check-sat)
; square-0-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-0-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-0-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-0-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-0-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-0-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-0-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-0-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-0-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-0-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-0-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-0-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-0-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-0-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-0-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-0-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-1-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-1-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-1-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-1-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-1-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-1-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-1-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-1-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-1-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-2-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-2-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-2-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-2-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-2-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-2-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-2-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-2-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-2-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-3-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-3-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-3-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-3-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-3-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-3-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-3-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-3-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-3-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-4-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-4-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-4-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-4-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-4-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-4-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-4-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-4-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-4-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-5-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-5-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-5-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-5-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-5-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-5-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-5-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-5-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-5-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-6-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-6-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-6-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-6-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-6-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-6-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-6-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-6-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-6-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-7-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-7-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-7-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-7-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-7-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-7-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-7-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-7-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-7-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-8-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-8-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-8-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-8-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-8-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-8-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-8-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-8-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-8-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-9-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-9-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-9-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-9-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-9-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-9-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-9-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-9-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-9-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-10-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-10-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-10-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-10-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-10-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-10-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-10-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-10-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-10-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-11-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-11-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-11-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-11-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-11-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-11-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-11-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-11-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-11-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-12-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-12-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-12-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-12-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-12-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-12-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-12-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-12-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-12-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-13-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-13-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-13-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-13-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-13-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-13-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-13-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-13-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-13-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-14-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-14-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-14-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-14-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-14-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-14-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-14-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-14-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-14-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-15-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-15-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-15-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-15-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-15-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-15-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-15-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-15-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-15-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-16-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-16-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-16-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-16-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-16-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-16-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-16-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-16-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-16-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-17-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-17-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-17-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-17-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-17-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-17-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-17-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-17-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-17-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-18-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-18-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-18-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-18-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-18-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-18-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-18-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-18-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-18-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-19-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-19-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-19-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-19-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-19-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-19-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-19-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-19-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-19-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-20-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-20-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-20-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-20-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-20-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-20-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-20-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-20-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-20-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-21-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-21-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-21-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-21-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-21-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-21-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-21-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-21-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-21-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-22-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-22-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-22-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-22-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-22-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-22-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-22-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-22-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-22-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-23-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-23-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-23-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 2) (= (mod d 2) 0))) (check-sat)
; square-23-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-23-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-23-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-23-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 2) (= (mod c 2) 0) (= d 0) (= (mod d 2) 0))) (check-sat)
; square-23-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-13
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 2) (= (mod b 2) 0) (= c 0) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-14
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= (mod a 2) 0) (= b 0) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; square-23-15
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= (mod a 2) 0) (= b 1) (= (mod b 2) 0) (= c 1) (= (mod c 2) 0) (= d 1) (= (mod d 2) 0))) (check-sat)
; reflect-0-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (= a 0))) (check-sat)
; reflect-1-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (= b 0))) (check-sat)
; reflect-1-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (= b 7))) (check-sat)
; reflect-2-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (= c 0))) (check-sat)
; reflect-2-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ (- 7 b) 1)) (= c (- (- 7 b) 1))) (= c 0))) (check-sat)
; reflect-2-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (= c 7))) (check-sat)
; reflect-3-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (= d 0))) (check-sat)
; reflect-3-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ (- 7 b) 1)) (= c (- (- 7 b) 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (= d 0))) (check-sat)
; reflect-3-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ (- 7 c) 1)) (= d (- (- 7 c) 1))) (= d 0))) (check-sat)
; reflect-3-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (= d 7))) (check-sat)
; reflect-4-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (= e 0))) (check-sat)
; reflect-4-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ (- 7 b) 1)) (= c (- (- 7 b) 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (= e 0))) (check-sat)
; reflect-4-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ (- 7 c) 1)) (= d (- (- 7 c) 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (= e 0))) (check-sat)
; reflect-4-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ (- 7 d) 1)) (= e (- (- 7 d) 1))) (= e 0))) (check-sat)
; reflect-4-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (= e 7))) (check-sat)
; reflect-5-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (= f 0))) (check-sat)
; reflect-5-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ (- 7 b) 1)) (= c (- (- 7 b) 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (= f 0))) (check-sat)
; reflect-5-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ (- 7 c) 1)) (= d (- (- 7 c) 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (= f 0))) (check-sat)
; reflect-5-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ (- 7 d) 1)) (= e (- (- 7 d) 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (= f 0))) (check-sat)
; reflect-5-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ (- 7 e) 1)) (= f (- (- 7 e) 1))) (= f 0))) (check-sat)
; reflect-5-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (= f 7))) (check-sat)
; reflect-6-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (= g 0))) (check-sat)
; reflect-6-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ (- 7 b) 1)) (= c (- (- 7 b) 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (= g 0))) (check-sat)
; reflect-6-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ (- 7 c) 1)) (= d (- (- 7 c) 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (= g 0))) (check-sat)
; reflect-6-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ (- 7 d) 1)) (= e (- (- 7 d) 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (= g 0))) (check-sat)
; reflect-6-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ (- 7 e) 1)) (= f (- (- 7 e) 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (= g 0))) (check-sat)
; reflect-6-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ (- 7 f) 1)) (= g (- (- 7 f) 1))) (= g 0))) (check-sat)
; reflect-6-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (= g 7))) (check-sat)
; reflect-7-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (>= h 0) (<= h 7) (or (= h (+ g 1)) (= h (- g 1))) (= h 0))) (check-sat)
; reflect-7-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ (- 7 b) 1)) (= c (- (- 7 b) 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (>= h 0) (<= h 7) (or (= h (+ g 1)) (= h (- g 1))) (= h 0))) (check-sat)
; reflect-7-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ (- 7 c) 1)) (= d (- (- 7 c) 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (>= h 0) (<= h 7) (or (= h (+ g 1)) (= h (- g 1))) (= h 0))) (check-sat)
; reflect-7-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ (- 7 d) 1)) (= e (- (- 7 d) 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (>= h 0) (<= h 7) (or (= h (+ g 1)) (= h (- g 1))) (= h 0))) (check-sat)
; reflect-7-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ (- 7 e) 1)) (= f (- (- 7 e) 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (>= h 0) (<= h 7) (or (= h (+ g 1)) (= h (- g 1))) (= h 0))) (check-sat)
; reflect-7-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ (- 7 f) 1)) (= g (- (- 7 f) 1))) (>= h 0) (<= h 7) (or (= h (+ g 1)) (= h (- g 1))) (= h 0))) (check-sat)
; reflect-7-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (>= h 0) (<= h 7) (or (= h (+ (- 7 g) 1)) (= h (- (- 7 g) 1))) (= h 0))) (check-sat)
; reflect-7-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 0) (>= b 0) (<= b 7) (or (= b (+ a 1)) (= b (- a 1))) (>= c 0) (<= c 7) (or (= c (+ b 1)) (= c (- b 1))) (>= d 0) (<= d 7) (or (= d (+ c 1)) (= d (- c 1))) (>= e 0) (<= e 7) (or (= e (+ d 1)) (= e (- d 1))) (>= f 0) (<= f 7) (or (= f (+ e 1)) (= f (- e 1))) (>= g 0) (<= g 7) (or (= g (+ f 1)) (= g (- f 1))) (>= h 0) (<= h 7) (or (= h (+ g 1)) (= h (- g 1))) (= h 7))) (check-sat)
