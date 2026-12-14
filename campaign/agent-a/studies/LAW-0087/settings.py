from itertools import product
cases=list(product(['space','plane'],range(2),['Direct','Opposite','Disorder','ReverseTag']))
angles=[[(3,5),(5,13),(8,17)],[(12,13),(4,5),(15,17)]]
phases=[[(3,4,5),(5,-12,13)],[(-8,15,17),(-4,-3,5)]]
steps=[['A','B','C','AB','AC','BC'],['ABC'],['ABab'],['Aa','Bb','Cc']]
held=['ACB','ABc','aBC','abC','ABCabc','ACbacB','ABAB','BAba','ACac','BCbc','ABCbca','ABAcBCa','ACBacb','ABcaB','ABba','ABCcba']
