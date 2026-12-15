# From LAW-0182 target rows, log determinant and the two C11 stars
awk '{for(i=3;i<=17;i++)printf "%s%s",$i,i==17?"\n":" "}' "$1/2601.fields" "$1/2611.fields"
