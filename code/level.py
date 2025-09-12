#!/usr/bin/python
# -*- coding: utf-8 -*-
#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame

from code.entity import Entity
from code.entityFactory import EntityFactory
from code.const import WIN_WIDTH  # precisa importar para passar no get_entity


class Level:
    def __init__(self, window, name, game_mode):
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        # agora passando WIN_WIDTH corretamente
        self.entity_list.extend(EntityFactory.get_entity('Level1Bg', WIN_WIDTH=WIN_WIDTH))

    def run(self):
        running = True
        while running:
            # --- trata eventos ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False  # sai do level e volta pro Game

            # --- desenha entidades ---
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()

            pygame.display.flip()

        return "EXIT"
