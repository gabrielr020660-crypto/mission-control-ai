"""Script auxiliar para gerar banners ASCII do projeto."""
import argparse
import pyfiglet
from rich.console import Console
from rich.align import Align
from rich.text import Text

console = Console()


def print_banner(text="Mission Control AI", font="ansi_shadow"):
    linha1 = pyfiglet.figlet_format("Global Solution", font=font)
    linha2 = pyfiglet.figlet_format(text, font=font)
    console.print(Align.center(Text(linha1, style="bold #A855F7")))
    console.print(Align.center(Text(linha2, style="bold #06B6D4")))
    console.print(Align.center(Text("── 2026.1 · Prompt Engineering and AI · FIAP ──", style="italic #8484A0")))


def main():
    parser = argparse.ArgumentParser(description="Gerador de banner ASCII")
    parser.add_argument("--fonts", action="store_true", help="Lista fontes disponíveis")
    parser.add_argument("--font", default="ansi_shadow", help="Fonte do PyFiglet")
    parser.add_argument("--text", default="Mission Control AI", help="Texto do banner")
    parser.add_argument("--demo", action="store_true", help="Mostra algumas fontes de exemplo")
    args = parser.parse_args()

    if args.fonts:
        for fonte in pyfiglet.FigletFont.getFonts():
            print(fonte)
        return

    if args.demo:
        for fonte in ["ansi_shadow", "slant", "big", "standard", "doom", "small", "digital", "isometric1"]:
            console.rule(fonte)
            print_banner(args.text, fonte)
        return

    print_banner(args.text, args.font)


if __name__ == "__main__":
    main()
