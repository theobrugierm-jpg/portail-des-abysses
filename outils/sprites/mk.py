import knightC,grids
grids.C32=knightC.build()
open('grids_out.py','w').write('C32='+repr(grids.C32))
