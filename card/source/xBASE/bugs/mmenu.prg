set deleted on
use bugs

do while .t.
	cls
	@ 5,18 prompt " List all "
	@ 6,18 prompt " Add new  "
	@ 7,18 prompt " Quit     "
	menu to mpick

	if mpick = 1
		browse
	endif
	if mpick = 2
		do addnew
	endif
	if mpick = 3 .or. mpick = 0
		close
		return
	endif
enddo
