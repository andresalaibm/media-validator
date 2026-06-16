"""
PyInstaller hook para tkinterdnd2
Garante que os arquivos nativos do tkinterdnd2 sejam incluídos no bundle
"""

from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs

# Coletar todos os arquivos de dados do tkinterdnd2
datas = collect_data_files('tkinterdnd2')

# Coletar bibliotecas dinâmicas se houver
binaries = collect_dynamic_libs('tkinterdnd2')

# Adicionar imports ocultos
hiddenimports = [
    'tkinterdnd2',
    'tkinterdnd2.TkinterDnD',
]

# Made with Bob
