import os
from collections import deque, OrderedDict

PAGE_SIZE = 4096

def ler_trace(arquivo):
    paginas = []
    with open(arquivo, "r") as f:
        for linha in f:
            partes = linha.strip().split()
            if not partes:
                continue
            try:
                endereco = int(partes[0], 16)
            except ValueError:
                continue
            pagina = endereco // PAGE_SIZE
            paginas.append(pagina)
    return paginas


def simular_fifo(paginas, nframes):
    quadros = deque()
    falhas = 0
    for p in paginas:
        if p in quadros:
            continue
        falhas += 1
        if len(quadros) < nframes:
            quadros.append(p)
        else:
            quadros.popleft()
            quadros.append(p)
    return falhas


def simular_lru(paginas, nframes):
    quadros = OrderedDict()
    falhas = 0
    for p in paginas:
        if p in quadros:
            quadros.move_to_end(p)
        else:
            falhas += 1
            if len(quadros) >= nframes:
                quadros.popitem(last=False)
            quadros[p] = True
    return falhas

def main():
    traces = ["bigone.trace", "bzip.trace", "gcc.trace", "sixpack.trace", "swim.trace"]
    frames = [4, 8, 12, 16, 20, 24, 28, 32]

    for trace in traces:
        if not os.path.exists(trace):
            print(f"Arquivo {trace} não encontrado, pulando...")
            continue
        paginas = ler_trace(trace)
        print(f"\n== Resultados para {trace} ==")
        print(f"Total de acessos: {len(paginas)}")
        for f in frames:
            fifo = simular_fifo(paginas, f)
            lru = simular_lru(paginas, f)
            if f<10:
                print(f"Frames = 0{f} | FIFO: {fifo} | LRU: {lru}")
            else:
                print(f"Frames = {f} | FIFO: {fifo} | LRU: {lru}")

if __name__ == "__main__":
    main()