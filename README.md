# Laboratório de Controle — Prova 3

Aplicação interativa para estudar análise e projeto de sistemas de controle por espaço de estados. Desenvolvida para a disciplina DCA 3701, da UFRN, por Ankier José Barreira Lima.

**Acessar a aplicação:** [ankier_PSC_prova3.streamlit.app](https://ankier_PSC_prova3.streamlit.app/)

## Executar localmente

É necessário ter Python 3.10 ou superior; a aplicação foi validada com Python 3.12.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Usar a aplicação

1. Na **Biblioteca de casos**, selecione um dos doze casos identificados por lista, modelo e objetivo. **Carregar dados** preenche o sistema e sugere as etapas correspondentes.
2. Na seção **Modelo do sistema**, selecione o domínio contínuo ou discreto e informe as matrizes ou os coeficientes da função de transferência.
3. Em **Etapas de análise**, marque uma ou mais operações e informe os polos de projeto, quando aplicável.
4. Pressione **Resolver questão** para gerar os cálculos selecionados.
5. Se desejar, identifique a questão, altere a forma de apresentação e escolha um bloco específico para capturar.
6. Para obter uma página sem os controles de edição, ative **Modo de captura**. Use **Voltar à edição** para retornar.
7. Também é possível baixar o relatório em HTML ou Markdown/LaTeX. O HTML pode ser aberto no navegador e impresso ou salvo como PDF.

As opções de apresentação ficam na barra lateral. Alterações nos dados não substituem a resolução exibida até que **Resolver questão** seja acionado novamente.

### Formato dos dados

- Matrizes: separe as colunas com espaços e as linhas com Enter ou ponto e vírgula. Exemplo: `0 1; -2 -3`.
- Vetores: use valores separados por espaços ou linhas; por exemplo, `0 1` ou `0; 1`.
- Números: ponto ou vírgula podem ser usados como separador decimal.
- Funções de transferência: informe numerador e denominador com coeficientes em ordem decrescente de potência, separados por espaços.
- Polos: separe os valores por ponto e vírgula. São aceitos `i`, `j` e o sinal `±`; exemplos: `-1±0,1j; -5; -12` e `-2; -2; -3`.

## Recursos disponíveis

- Análise de estabilidade interna, polos e polinômio característico.
- Testes de controlabilidade e observabilidade, com as matrizes construídas pelas potências de A e os respectivos determinantes e postos.
- Conversão de funções de transferência para formas canônicas controlável ou observável, inclusive quando D é diferente de zero.
- Projeto de realimentação de estados e observador por Ackermann, apresentando as etapas do cálculo e a conferência dos polos.
- Combinação de realimentação e observador pelo princípio da separação.
- Projeto de seguidor de referência em sistemas contínuos e discretos.
- Discretização exata para entrada constante entre amostras, com cálculo de $G(T)=e^{AT}$ e $H(T)=\int_0^T e^{A\tau}B\,d\tau$.
- Simulação opcional da saída e visualização do plano de polos; os dados podem ser exportados em CSV.
- Relatórios para impressão em HTML e para consulta em Markdown/LaTeX.

## Convenções adotadas

- Realimentação: $u=Kx$. As matrizes de malha fechada são $A+BK$ no contínuo e $G+HK$ no discreto.
- Ganho de Ackermann: $K=-e_n^T U^{-1}q(A)$.
- Observador: $L=q(A)V^{-1}e_n$, com dinâmica do erro $A-LC$ ou $G-LC$.
- Seguidor contínuo: $e=y-r$, $\dot{\xi}=y-r$ e $u=k_1\xi+K_2x$.
- Seguidor discreto: o relatório mostra o cálculo de Ackermann de $K_A$, a conversão $\widehat K=-K_A$ e a transformação $[k_2\;k_1]=(\widehat K+[0\;\cdots\;0\;1])Q^{-1}$. A lei implementada é $u_k=-k_2x_k+k_1v_k$.

## Escopo e observações

- A aplicação atende sistemas SISO reais de ordem entre 1 e 6.
- Não faz alocação parcial de polos quando falta controlabilidade ou observabilidade completa. Nessas situações, informa a condição e evita calcular inversas singulares.
- O seguidor discreto exige $D=0$ e uma matriz de transformação $Q$ não singular.
- A exponencial simbólica está disponível até ordem 3 quando os autovalores podem ser expressos sem resolver equações gerais de grau 3 ou 4. Para matrizes nilpotentes, a expansão finita é exata em todas as ordens suportadas.
- Em outros casos, a discretização usa uma exponencial numérica em blocos, com 12 algarismos significativos, e identifica essa aproximação. O projeto subsequente é exato em relação aos valores aproximados obtidos.
- A estabilidade apresentada é a estabilidade interna da realização, determinada pelos autovalores e incluindo casos na fronteira. Ela não equivale à estabilidade BIBO de uma função de transferência após cancelamentos.
- O HTML renderiza as equações com MathJax via CDN. Os dados já estão incluídos no documento exportado; não são enviados a um serviço externo de cálculo.

## Referências

A apresentação dos cálculos segue principalmente o capítulo 7 de `SisContr(2).pdf`, em especial as seções 7.4 a 7.18 (aproximadamente as páginas impressas 65 a 87). As questões preparadas e a sequência de resolução também se baseiam nas atividades da terceira lista e no 4º Exercício da 3ª Unidade.

## Testes

```bash
python -m pip install pytest
python -m pytest -q
```

A suíte cobre exemplos, conversões, ganhos, polos repetidos, estabilidade na fronteira, exponenciais matriciais, seguidores e interações da interface com Streamlit AppTest.
