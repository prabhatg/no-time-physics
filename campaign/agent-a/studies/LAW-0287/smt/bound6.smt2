; benchmark generated from python API
(set-info :status unknown)
(declare-fun A0 () Int)
(declare-fun A1 () Int)
(declare-fun A2 () Int)
(declare-fun A3 () Int)
(declare-fun A4 () Int)
(declare-fun A5 () Int)
(declare-fun B0 () Int)
(declare-fun B1 () Int)
(declare-fun B2 () Int)
(declare-fun B3 () Int)
(declare-fun B4 () Int)
(declare-fun B5 () Int)
(declare-fun C0 () Int)
(declare-fun C1 () Int)
(declare-fun C2 () Int)
(declare-fun C3 () Int)
(declare-fun C4 () Int)
(declare-fun C5 () Int)
(declare-fun D0 () Int)
(declare-fun D1 () Int)
(declare-fun D2 () Int)
(declare-fun D3 () Int)
(declare-fun D4 () Int)
(declare-fun D5 () Int)
(declare-fun net () Int)
(assert
 (>= A0 0))
(assert
 (>= A1 0))
(assert
 (>= A2 0))
(assert
 (>= A3 0))
(assert
 (>= A4 0))
(assert
 (>= A5 0))
(assert
 (>= B0 0))
(assert
 (>= B1 0))
(assert
 (>= B2 0))
(assert
 (>= B3 0))
(assert
 (>= B4 0))
(assert
 (>= B5 0))
(assert
 (>= C0 0))
(assert
 (>= C1 0))
(assert
 (>= C2 0))
(assert
 (>= C3 0))
(assert
 (>= C4 0))
(assert
 (>= C5 0))
(assert
 (>= D0 0))
(assert
 (>= D1 0))
(assert
 (>= D2 0))
(assert
 (>= D3 0))
(assert
 (>= D4 0))
(assert
 (>= D5 0))
(assert
 (= (- A0 B0) 1))
(assert
 (= (- C0 D0) net))
(assert
 (= (mod (+ (+ (+ A0 B0) C0) D0) 2) 0))
(assert
 (= (- A1 B1) 1))
(assert
 (= (- C1 D1) net))
(assert
 (= (mod (+ (+ (+ A1 B1) C1) D1) 2) 0))
(assert
 (= (- A2 B2) 1))
(assert
 (= (- C2 D2) net))
(assert
 (= (mod (+ (+ (+ A2 B2) C2) D2) 2) 0))
(assert
 (= (- A3 B3) 1))
(assert
 (= (- C3 D3) net))
(assert
 (= (mod (+ (+ (+ A3 B3) C3) D3) 2) 0))
(assert
 (= (- A4 B4) 1))
(assert
 (= (- C4 D4) net))
(assert
 (= (mod (+ (+ (+ A4 B4) C4) D4) 2) 0))
(assert
 (= (- A5 B5) 1))
(assert
 (= (- C5 D5) net))
(assert
 (= (mod (+ (+ (+ A5 B5) C5) D5) 2) 0))
(assert
 (= net (- 1)))
(assert
 (let ((?x452 (+ (+ (+ (+ (+ (+ (+ 0 A0) A1) A2) A3) A4) A5) B0)))
(let ((?x597 (+ (+ (+ (+ (+ (+ (+ ?x452 B1) B2) B3) B4) B5) C0) C1)))
(let ((?x457 (+ (+ (+ (+ (+ (+ (+ ?x597 C2) C3) C4) C5) D0) D1) D2)))
(= (+ (+ (+ ?x457 D3) D4) D5) 12)))))
(check-sat)
