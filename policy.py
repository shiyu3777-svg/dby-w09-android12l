"""Report aggregate symbol counts without exposing addresses or code."""
from argparse import ArgumentParser
from elftools.elf.elffile import ELFFile

parser = ArgumentParser(description=__doc__)
parser.add_argument("library")
args = parser.parse_args()
try:
    with open(args.library, "rb") as stream:
        symbols = ELFFile(stream).get_section_by_name(".dynsym")
        if symbols is None:
            parser.exit(1, "No dynamic symbol table.\n")
        count = sum("loadConfigEv" in s.name and s["st_shndx"] != "SHN_UNDEF"
                    for s in symbols.iter_symbols())
        print("Defined matches:", count)
except Exception:
    parser.exit(2, "Cannot inspect this ELF input.\n")
