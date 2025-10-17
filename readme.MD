# Simulação de Algoritmos de Substituição de Página de Memória: FIFO vs LRU

Trabalho feito para a disciplina de Sistemas Operacionais para simular políticas de substituição de páginas. A ideia é rodar traces de endereços e contar falhas de página usando FIFO e LRU.

## Observação importante

Os traces utilizados neste trabalho foram retirados do repositório: https://www.inf.unioeste.br/~marcio/SO/trace/, e o trabalho realizado na disciplina foi feito baseado no trabalho relacionado: https://www.inf.unioeste.br/~marcio/SO/Trabalho2Bim.pdf. 

## Como funciona

- Cada linha do trace tem um endereço (hex) e um tipo de acesso (R/W). O código usa só o endereço.
- O endereço é convertido em número de página com PAGE_SIZE = 4096.
- Simulamos o acesso através das funções:
  - FIFO: [`simular_fifo`]
  - LRU: [`simular_lru`]

Funções chaves do código:

- Parser de trace para realizar a leitura: [`ler_trace`]
- Ponto de entrada: [`main`]

## Requisito

- Python 3.8+ (qualquer versão acima do 3 deve servir)

## Como rodar

Utilize o terminal na mesma página do código e rode o seguinte comando:

```sh
python3 simulador.py
```

## Possíveis Alterações

- Tamanho de página
  Para alterar o tamanho de página, altere o `PAGE_SIZE` no começo do código.
- Traces
  É possível alterar a lista de traces na função main, na variável `traces`.
- Conjunto de frames
  Se quiser utilizar outro conjunto de frames, basta alterar a variável frames, localizada abaixo de frames.

## O que foi implementado

- FIFO com `deque` (primeiro que entra é o primeiro que sai).
- LRU com `OrderedDict` (quem usa mais recente vai para o fim, o menos recente sai quando precisa).
