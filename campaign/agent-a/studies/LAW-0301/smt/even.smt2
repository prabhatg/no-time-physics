; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () (_ BitVec 8))
(declare-fun u () (_ BitVec 8))
(declare-fun j () (_ BitVec 8))
(assert
 (= (bvsmod w (_ bv2 8)) (_ bv0 8)))
(assert
 (= (bvsmod u (_ bv2 8)) (_ bv0 8)))
(assert
 (let ((?x37 (bvsub (bvmul w (bvadd w (bvmul (_ bv2 8) (bvsub (_ bv11 8) (bvmul (_ bv2 8) j))))) (bvmul u (bvadd u (bvmul (_ bv2 8) (bvsub (_ bv10 8) (bvmul (_ bv2 8) j))))))))
(and (distinct (bvsmod ?x37 (_ bv4 8)) (_ bv0 8)) true)))
(check-sat)
