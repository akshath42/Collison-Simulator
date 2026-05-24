import pygame


WHITE = (235, 235, 235)
DIM = (140, 140, 140)
FIELD_BG = (50, 50, 50)
FIELD_BG_FOCUSED = (75, 75, 95)
FIELD_BORDER = (110, 110, 110)
FIELD_BORDER_FOCUSED = (180, 200, 255)
BUTTON_BG = (60, 110, 60)
BUTTON_BG_HOVER = (80, 150, 80)
ERROR = (230, 110, 110)


class TextField:
    def __init__(self, rect, label, initial="", allow_negative=False):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.value = str(initial)
        self.focused = False
        self.allow_negative = allow_negative

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.focused = self.rect.collidepoint(event.pos)
        elif event.type == pygame.KEYDOWN and self.focused:
            if event.key == pygame.K_BACKSPACE:
                self.value = self.value[:-1]
            else:
                ch = event.unicode
                if ch.isdigit():
                    self.value += ch
                elif ch == "." and "." not in self.value:
                    self.value += ch
                elif ch == "-" and self.allow_negative and len(self.value) == 0:
                    self.value += ch

    def parse(self):
        if not self.value or self.value in ("-", ".", "-."):
            return None
        try:
            return float(self.value)
        except ValueError:
            return None

    def draw(self, surface, font):
        label_surf = font.render(self.label, True, WHITE)
        label_pos = (self.rect.x - label_surf.get_width() - 10,
                     self.rect.y + (self.rect.height - label_surf.get_height()) // 2)
        surface.blit(label_surf, label_pos)

        bg = FIELD_BG_FOCUSED if self.focused else FIELD_BG
        border = FIELD_BORDER_FOCUSED if self.focused else FIELD_BORDER
        pygame.draw.rect(surface, bg, self.rect)
        pygame.draw.rect(surface, border, self.rect, 2)

        text_surf = font.render(self.value, True, WHITE)
        text_y = self.rect.y + (self.rect.height - text_surf.get_height()) // 2
        surface.blit(text_surf, (self.rect.x + 8, text_y))

        if self.focused and (pygame.time.get_ticks() // 500) % 2 == 0:
            cursor_x = self.rect.x + 8 + text_surf.get_width() + 2
            pygame.draw.line(surface, WHITE,
                             (cursor_x, self.rect.y + 6),
                             (cursor_x, self.rect.y + self.rect.height - 6), 2)


class SetupScreen:
    def __init__(self, screen_size, font, title_font, initial_values):
        self.font = font
        self.title_font = title_font
        self.screen_w, self.screen_h = screen_size
        self.error = None

        m1, v1, m2, v2 = initial_values

        field_w, field_h = 110, 32
        col1_x = 200
        col2_x = 590
        mass_y = 150
        vel_y = 200

        self.fields = [
            TextField((col1_x, mass_y, field_w, field_h), "Mass",     f"{m1:g}", allow_negative=False),
            TextField((col1_x, vel_y,  field_w, field_h), "Velocity", f"{v1:g}", allow_negative=True),
            TextField((col2_x, mass_y, field_w, field_h), "Mass",     f"{m2:g}", allow_negative=False),
            TextField((col2_x, vel_y,  field_w, field_h), "Velocity", f"{v2:g}", allow_negative=True),
        ]
        self.fields[0].focused = True

        btn_w, btn_h = 140, 40
        self.start_rect = pygame.Rect(
            (self.screen_w - btn_w) // 2, 270, btn_w, btn_h
        )

        self.col1_header_x = col1_x - 30
        self.col2_header_x = col2_x - 30

    def _focus_next(self, direction):
        idx = next((i for i, f in enumerate(self.fields) if f.focused), -1)
        for f in self.fields:
            f.focused = False
        if idx == -1:
            self.fields[0].focused = True
        else:
            self.fields[(idx + direction) % len(self.fields)].focused = True

    def _validate(self):
        parsed = [f.parse() for f in self.fields]
        if any(v is None for v in parsed):
            self.error = "All fields are required and must be numbers."
            return None
        m1, v1, m2, v2 = parsed
        if m1 <= 0 or m2 <= 0:
            self.error = "Mass must be a positive number."
            return None
        self.error = None
        return (m1, v1, m2, v2)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_TAB:
            direction = -1 if (event.mod & pygame.KMOD_SHIFT) else 1
            self._focus_next(direction)
            return None
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            return self._validate()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.start_rect.collidepoint(event.pos):
                return self._validate()
        for f in self.fields:
            f.handle_event(event)
        return None

    def draw(self, surface):
        title = self.title_font.render("Collision Simulator", True, WHITE)
        surface.blit(title, ((self.screen_w - title.get_width()) // 2, 25))

        subtitle = self.font.render("Setup", True, DIM)
        surface.blit(subtitle, ((self.screen_w - subtitle.get_width()) // 2, 65))

        h1 = self.font.render("Block 1", True, (220, 80, 80))
        h2 = self.font.render("Block 2", True, (80, 140, 220))
        surface.blit(h1, (self.col1_header_x, 110))
        surface.blit(h2, (self.col2_header_x, 110))

        for f in self.fields:
            f.draw(surface, self.font)

        mouse_pos = pygame.mouse.get_pos()
        hovered = self.start_rect.collidepoint(mouse_pos)
        pygame.draw.rect(surface, BUTTON_BG_HOVER if hovered else BUTTON_BG, self.start_rect)
        pygame.draw.rect(surface, WHITE, self.start_rect, 2)
        btn_label = self.font.render("START", True, WHITE)
        surface.blit(btn_label, (
            self.start_rect.x + (self.start_rect.width - btn_label.get_width()) // 2,
            self.start_rect.y + (self.start_rect.height - btn_label.get_height()) // 2,
        ))

        if self.error:
            err_surf = self.font.render(self.error, True, ERROR)
            surface.blit(err_surf, ((self.screen_w - err_surf.get_width()) // 2, 325))

        hint = self.font.render("Tab: next field    Enter: start", True, DIM)
        surface.blit(hint, ((self.screen_w - hint.get_width()) // 2, self.screen_h - hint.get_height() - 8))
