#include <unistd.h>

static void	usage(void)
{
	write(1, "options: abcdefghijklmnopqrstuvwxyz\n", 36);
}

static void	print_options(unsigned int opts)
{
	int		bit;
	char	c;

	bit = 31;
	while (bit >= 0)
	{
		c = ((opts >> bit) & 1) + '0';
		write(1, &c, 1);
		if (bit % 8 == 0 && bit != 0)
			write(1, " ", 1);
		bit--;
	}
	write(1, "\n", 1);
}

int	main(int argc, char **argv)
{
	unsigned int	opts;
	int				i;
	int				j;

	if (argc == 1)
	{
		usage();
		return (0);
	}
	opts = 0;
	i = 1;
	while (i < argc)
	{
		if (argv[i][0] == '-')
		{
			j = 1;
			while (argv[i][j])
			{
				if (argv[i][j] < 'a' || argv[i][j] > 'z')
				{
					write(1, "Invalid Option\n", 15);
					return (0);
				}
				opts |= 1u << (argv[i][j] - 'a');
				j++;
			}
		}
		i++;
	}
	if (opts & (1u << ('h' - 'a')))
		usage();
	else
		print_options(opts);
	return (0);
}
