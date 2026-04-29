#
## EPITECH PROJECT, 2025
## 103cipher
## File description:
## Makefile
#

NAME = Build
all	:	$(NAME)

$(NAME):
	cp main.py 106bombyx
	chmod +x 106bombyx

clean: 
	rm -f *.o
	rm -f *~
	rm -f *Zone.Identifier
	rm -f *.pch
	rm -f utils/*~
	rm -f include/*.pch

fclean: clean
	rm 106bombyx

re: fclean all