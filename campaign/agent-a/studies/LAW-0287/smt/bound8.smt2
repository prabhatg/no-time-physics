; benchmark generated from python API
(set-info :status unknown)
(declare-fun A0 () Int)
(declare-fun A1 () Int)
(declare-fun A2 () Int)
(declare-fun A3 () Int)
(declare-fun A4 () Int)
(declare-fun A5 () Int)
(declare-fun A6 () Int)
(declare-fun A7 () Int)
(declare-fun B0 () Int)
(declare-fun B1 () Int)
(declare-fun B2 () Int)
(declare-fun B3 () Int)
(declare-fun B4 () Int)
(declare-fun B5 () Int)
(declare-fun B6 () Int)
(declare-fun B7 () Int)
(declare-fun C0 () Int)
(declare-fun C1 () Int)
(declare-fun C2 () Int)
(declare-fun C3 () Int)
(declare-fun C4 () Int)
(declare-fun C5 () Int)
(declare-fun C6 () Int)
(declare-fun C7 () Int)
(declare-fun D0 () Int)
(declare-fun D1 () Int)
(declare-fun D2 () Int)
(declare-fun D3 () Int)
(declare-fun D4 () Int)
(declare-fun D5 () Int)
(declare-fun D6 () Int)
(declare-fun D7 () Int)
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
 (>= A6 0))
(assert
 (>= A7 0))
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
 (>= B6 0))
(assert
 (>= B7 0))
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
 (>= C6 0))
(assert
 (>= C7 0))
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
 (>= D6 0))
(assert
 (>= D7 0))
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
 (= (- A6 B6) 1))
(assert
 (= (- C6 D6) net))
(assert
 (= (mod (+ (+ (+ A6 B6) C6) D6) 2) 0))
(assert
 (= (- A7 B7) 1))
(assert
 (= (- C7 D7) net))
(assert
 (= (mod (+ (+ (+ A7 B7) C7) D7) 2) 0))
(assert
 (= net (- 1)))
(assert
 (let ((?x809 (+ (+ (+ (+ (+ (+ (+ 0 A0) A1) A2) A3) A4) A5) A6)))
(let ((?x206 (+ (+ (+ (+ (+ (+ (+ ?x809 A7) B0) B1) B2) B3) B4) B5)))
(let ((?x510 (+ (+ (+ (+ (+ (+ (+ ?x206 B6) B7) C0) C1) C2) C3) C4)))
(let ((?x500 (+ (+ (+ (+ (+ (+ (+ ?x510 C5) C6) C7) D0) D1) D2) D3)))
(= (+ (+ (+ (+ ?x500 D4) D5) D6) D7) 16))))))
(check-sat)
