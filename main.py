import pygame
from scripts.ingrediente import Ingrediente
from scripts.pizza import Pizza

pygame.init()

LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo da Pizzaria")

clock = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 26)
fonte_titulo = pygame.font.SysFont(None, 30, bold=True)

fundo = pygame.transform.scale(
    pygame.image.load("assets/fundo_pizzaria.png").convert(),
    (800, 600)
)

pizza = Pizza(430, 350)

ingredientes = [
    Ingrediente("Molho", 40, 120, "assets/molho.png"),
    Ingrediente("Queijo", 40, 200, "assets/queijo.png"),
    Ingrediente("Calabresa", 40, 280, "assets/calabresa.png"),
    Ingrediente("Tomate", 40, 360, "assets/tomate.png"),
]

def configurar_nivel(nivel):
    if nivel == 1:
        return ["Molho", "Queijo"], 0
    if nivel == 2:
        return ["Molho", "Queijo", "Tomate"], 20
    if nivel == 3:
        return ["Molho", "Queijo", "Calabresa", "Tomate"], 15
    if nivel == 4:
        return ["Molho", "Queijo", "Tomate", "Calabresa", "Tomate"], 12

nivel = 1
pedido, tempo_max = configurar_nivel(nivel)
inicio = pygame.time.get_ticks()

pontos = 0
mensagem = ""
tempo_msg = 0

botao_entregar = pygame.Rect(580, 480, 180, 60)
comanda = pygame.Rect(250, 40, 300, 160)

rodando = True
while rodando:
    clock.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for ing in ingredientes:
                if ing.clicado(evento):
                    if ing.nome in pedido:
                        if not pizza.adicionar(ing.nome, ing.img, pedido):
                            pontos -= 1
                            mensagem = "Ingrediente a mais!"
                            tempo_msg = pygame.time.get_ticks()
                    else:
                        pontos -= 2
                        mensagem = "Ingrediente errado!"
                        tempo_msg = pygame.time.get_ticks()

            if botao_entregar.collidepoint(evento.pos):
                if pizza.nomes() == pedido:
                    pontos += 10 + nivel
                    mensagem = "Pedido correto!"
                    nivel += 1
                else:
                    pontos -= 5
                    mensagem = "Pedido errado!"

                if nivel > 4:
                    nivel = 1

                pizza.limpar()
                pedido, tempo_max = configurar_nivel(nivel)
                inicio = pygame.time.get_ticks()
                tempo_msg = pygame.time.get_ticks()

    tela.blit(fundo, (0, 0))

    for ing in ingredientes:
        ing.desenhar(tela)

    pizza.desenhar(tela)

    pygame.draw.rect(tela, (245, 245, 245), comanda)
    pygame.draw.rect(tela, (0, 0, 0), comanda, 2)
    tela.blit(fonte_titulo.render("COMANDA", True, (0, 0, 0)), (350, 50))

    for i, item in enumerate(pedido):
        tela.blit(
            fonte.render(f"{i+1}. {item}", True, (0, 0, 0)),
            (270, 85 + i * 22)
        )

    pygame.draw.rect(tela, (220, 220, 220), botao_entregar)
    tela.blit(fonte.render("ENTREGAR", True, (0, 0, 0)), (620, 500))

    tela.blit(fonte.render(f"Pontos: {pontos}", True, (0, 0, 0)), (20, 20))
    tela.blit(fonte.render(f"Nível: {nivel}", True, (0, 0, 0)), (20, 50))

    if tempo_max > 0:
        tempo = (pygame.time.get_ticks() - inicio) // 1000
        restante = tempo_max - tempo
        tela.blit(fonte.render(f"Tempo: {restante}", True, (0, 0, 0)), (20, 80))
        if restante <= 0:
            mensagem = "Tempo esgotado!"
            nivel = 1
            pontos = 0
            pizza.limpar()
            pedido, tempo_max = configurar_nivel(nivel)
            inicio = pygame.time.get_ticks()
            tempo_msg = pygame.time.get_ticks()

    if mensagem and pygame.time.get_ticks() - tempo_msg < 1500:
        tela.blit(
            fonte_titulo.render(mensagem, True, (200, 0, 0)),
            (300, 520)
        )

    pygame.display.flip()

pygame.quit()
