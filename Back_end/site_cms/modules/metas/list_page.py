"""Lista compacta de metas: leitura de publicação, filtros e operações em lote.

Somente apresentação. As regras de publicação/origem continuam no serviço existente.
"""
import reflex as rx

from Back_end.interface.layouts.admin_layout import admin_layout
from Back_end.interface.theme.semantic import BORDER, SURFACE, TEXT_PRIMARY, TEXT_SECONDARY
from Back_end.interface.theme.typography import FONT_FAMILY_PRIMARY, FONT_FAMILY_SECUNDARY
from Back_end.site_cms.modules.metas.schema import FIELD_LABELS, META_FIELD_KEYS
from Back_end.site_cms.modules.metas.state import MetaCmsState as S

BLUE = "#0766A5"
BLUE_LIGHT = "#EFF7FC"
GREEN = "#237A53"
GREEN_LIGHT = "#EFF9F2"
AMBER = "#A15E18"
AMBER_LIGHT = "#FFF6E9"
GRAY = "#667085"
GRAY_LIGHT = "#F5F6F8"


def _section_heading(title: str, subtitle: str) -> rx.Component:
    return rx.vstack(
        rx.heading(title, font_size="1.06rem", color=TEXT_PRIMARY, font_weight="700"),
        rx.text(subtitle, font_size="0.79rem", color=TEXT_SECONDARY),
        align="start", spacing="1", width="100%",
    )


def _stat_button(label: str, value, helper: str, icon: str, filter_value: str,
                 accent: str, light: str) -> rx.Component:
    return rx.button(
        rx.hstack(
            rx.vstack(
                rx.text(label, font_size="0.77rem", font_weight="600", color=TEXT_SECONDARY),
                rx.heading(value, font_size="1.72rem", font_weight="750", color=TEXT_PRIMARY),
                rx.text(helper, font_size="0.69rem", color=TEXT_SECONDARY),
                align="start", spacing="1",
            ),
            rx.spacer(),
            rx.box(rx.icon(tag=icon, size=19, color=accent),
                   padding="0.55rem", border_radius="10px", background=light),
            width="100%", align="center", spacing="2",
        ),
        on_click=S.bulk_set_filter(filter_value),
        variant="outline",
        width="100%", height="auto", min_height="106px", padding="0.9rem 1rem",
        background=rx.cond(S.bulk_filter == filter_value, light, SURFACE),
        border=rx.cond(S.bulk_filter == filter_value,
                       f"2px solid {accent}", f"1px solid {BORDER}"),
        border_radius="12px", text_align="left", white_space="normal",
        cursor="pointer", _hover={"background": light},
        aria_label=f"Filtrar metas: {label}",
    )


def _selected_card() -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.vstack(
                rx.text("Selecionadas", font_size="0.77rem", font_weight="600",
                        color=TEXT_SECONDARY),
                rx.heading(S.bulk_selected_count, font_size="1.72rem", font_weight="750",
                           color=TEXT_PRIMARY),
                rx.text("Prontas para ações em lote", font_size="0.69rem", color=TEXT_SECONDARY),
                align="start", spacing="1",
            ),
            rx.spacer(),
            rx.box(rx.icon(tag="list_checks", size=19, color=BLUE),
                   padding="0.55rem", border_radius="10px", background=BLUE_LIGHT),
            width="100%", align="center", spacing="2",
        ),
        width="100%", min_height="106px", padding="0.9rem 1rem",
        border=f"1px solid {BORDER}", border_radius="12px", background=SURFACE,
    )


def _summary() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            _section_heading(
                "Central de publicação",
                "Situação das fichas no site e alterações que ainda precisam ser publicadas.",
            ),
            rx.spacer(),
            rx.button(rx.icon(tag="refresh_cw", size=15), "Recarregar dados",
                      on_click=S.load_metas, variant="outline", size="2"),
            align="center", width="100%", wrap="wrap", spacing="3",
        ),
        rx.grid(
            _stat_button("Publicadas sem pendências", S.bulk_published_count,
                         "Clique para filtrar", "check_circle", "Publicado", GREEN, GREEN_LIGHT),
            _stat_button("Rascunhos pendentes", S.bulk_pending_count,
                         "Aguardando publicação", "file_pen_line", "Rascunho pendente",
                         AMBER, AMBER_LIGHT),
            _stat_button("Ainda não publicadas", S.bulk_unpublished_count,
                         "Sem versão pública", "circle_dashed", "Não publicado",
                         GRAY, GRAY_LIGHT),
            _selected_card(),
            columns={"initial": "1", "sm": "2", "xl": "4"},
            spacing="3", width="100%",
        ),
        align="stretch", spacing="3", width="100%",
    )


def _filter_control(label: str, options: list[tuple[str, str]], value, on_change,
                    width: str = "100%") -> rx.Component:
    return rx.vstack(
        rx.text(label, font_size="0.77rem", font_weight="600", color=TEXT_PRIMARY),
        rx.select.root(
            rx.select.trigger(width=width, min_height="38px"),
            rx.select.content(
                *[rx.select.item(name, value=code) for name, code in options],
                position="popper",
            ),
            value=value, on_change=on_change,
        ),
        spacing="2", align="stretch", width="100%",
    )


def _filters() -> rx.Component:
    return rx.box(
        rx.vstack(
            _section_heading("Localizar e comparar", "Busque metas ou escolha qual campo deseja analisar."),
            rx.grid(
                rx.vstack(
                    rx.text("Buscar meta", font_size="0.77rem", font_weight="600",
                            color=TEXT_PRIMARY),
                    rx.input(
                        placeholder="Número, título ou eixo da meta...",
                        value=S.search_text, on_change=S.set_search_text,
                        width="100%", min_height="38px",
                    ),
                    align="stretch", spacing="2", width="100%",
                ),
                _filter_control("Situação da publicação", [
                    ("Todas as metas", "todos"),
                    ("Publicadas sem pendências", "Publicado"),
                    ("Rascunhos pendentes", "Rascunho pendente"),
                    ("Não publicadas", "Não publicado"),
                ], S.bulk_filter, S.bulk_set_filter),
                _filter_control("Informações da ficha", [
                    ("Todos os campos da ficha", "__all__"),
                    *[(FIELD_LABELS[key], key) for key in META_FIELD_KEYS],
                ], S.bulk_field, S.bulk_set_field),
                columns={"initial": "1", "md": "2", "xl": "3"},
                spacing="3", width="100%", align_items="end",
            ),
            rx.text(
                "Ao escolher um campo específico, você verá a origem SMAE/CMS e "
                "uma prévia do conteúdo publicado e do rascunho em cada meta.",
                font_size="0.75rem", color=TEXT_SECONDARY,
            ),
            align="stretch", spacing="3",
        ),
        background=SURFACE, border=f"1px solid {BORDER}",
        border_radius="12px", padding="1rem", width="100%",
    )


def _confirm_panel() -> rx.Component:
    return rx.cond(
        S.bulk_confirm_action != "",
        rx.vstack(
            rx.hstack(
                rx.icon(tag="shield_check", size=19, color=BLUE),
                rx.heading("Confirme antes de aplicar", font_size="1.0rem", color=TEXT_PRIMARY),
                spacing="2", align="center",
            ),
            rx.text(S.bulk_action_label, " • ", S.bulk_confirm_count, " meta(s)",
                    font_weight="600", color=TEXT_PRIMARY),
            rx.text("Abrangência: ", S.bulk_field_label,
                    font_size="0.81rem", color=TEXT_SECONDARY),
            rx.cond(
                S.bulk_confirm_action == "publish_all",
                rx.text("Esta publicação considera todas as metas pendentes, "
                        "inclusive as que não aparecem no filtro atual. "
                        "Excluídas por conflito ou ausência de rascunho: ",
                        S.bulk_confirm_excluded, font_size="0.79rem", color=AMBER),
                rx.text("A operação será aplicada somente às metas selecionadas.",
                        font_size="0.79rem", color=TEXT_SECONDARY),
            ),
            rx.text("Publicar aplica a ficha inteira de cada meta. "
                    "Mudar a origem CMS/SMAE apenas altera o rascunho.",
                    font_size="0.77rem", color=TEXT_SECONDARY),
            rx.hstack(
                rx.button("Confirmar operação", on_click=S.bulk_execute,
                          color_scheme="blue", loading=S.bulk_working,
                          disabled=S.bulk_working),
                rx.button("Cancelar", on_click=S.bulk_cancel,
                          variant="outline", disabled=S.bulk_working),
                spacing="2", wrap="wrap",
            ),
            align="stretch", spacing="2", width="100%", padding="1rem",
            background=SURFACE, border=f"2px solid {BLUE}", border_radius="12px",
        ),
        rx.box(),
    )


def _actions() -> rx.Component:
    return rx.box(
        rx.vstack(
            _section_heading("Ações em lote", "Marque metas na lista abaixo ou publique todas as pendentes de uma vez."),
            rx.grid(
                rx.vstack(
                    rx.hstack(rx.icon(tag="database", size=17, color=BLUE),
                              rx.text("Origem dos dados", font_weight="700", color=TEXT_PRIMARY),
                              spacing="2", align="center"),
                    rx.text("Aplica a escolha do campo acima às metas selecionadas. "
                            "As alterações permanecem em rascunho.",
                            font_size="0.77rem", color=TEXT_SECONDARY),
                    rx.cond(S.can_edit_content,
                        rx.hstack(
                            rx.button("Fixar no CMS", on_click=S.bulk_request("cms"),
                                      color_scheme="blue", variant="soft", size="2"),
                            rx.button("Usar SMAE", on_click=S.bulk_request("smae"),
                                      color_scheme="blue", variant="outline", size="2"),
                            wrap="wrap", spacing="2",
                        ),
                        rx.text("Sem permissão de edição", font_size="0.75rem", color=TEXT_SECONDARY),
                    ),
                    spacing="3", align="stretch", padding="0.95rem",
                    border=f"1px solid {BORDER}", border_radius="10px", width="100%",
                ),
                rx.vstack(
                    rx.hstack(rx.icon(tag="send", size=17, color=GREEN),
                              rx.text("Publicação", font_weight="700", color=TEXT_PRIMARY),
                              spacing="2", align="center"),
                    rx.text("Publica o rascunho completo de cada meta, "
                            "não apenas o campo selecionado.",
                            font_size="0.77rem", color=TEXT_SECONDARY),
                    rx.cond(S.can_publish_content,
                        rx.vstack(
                            rx.input(placeholder="Nota de publicação (opcional)",
                                     value=S.bulk_publication_note,
                                     on_change=S.bulk_set_publication_note,
                                     width="100%", max_length=500),
                            rx.hstack(
                                rx.button("Publicar selecionadas", on_click=S.bulk_request("publish"),
                                          color_scheme="green", variant="soft", size="2"),
                                rx.button("Publicar TODAS as pendentes",
                                          on_click=S.bulk_request("publish_all"),
                                          color_scheme="green", size="2"),
                                spacing="2", wrap="wrap",
                            ),
                            spacing="2", width="100%", align="stretch",
                        ),
                        rx.text("Sem permissão de publicação", font_size="0.75rem", color=TEXT_SECONDARY),
                    ),
                    spacing="3", align="stretch", padding="0.95rem",
                    border=f"1px solid {BORDER}", border_radius="10px", width="100%",
                ),
                columns={"initial": "1", "lg": "2"}, spacing="3", width="100%",
            ),
            rx.text(
                "Todos os campos: somente valores disponíveis na origem escolhida são usados. "
                "SMAE sem valor não apaga conteúdo do CMS. "
                "Publicar todas ignora busca e filtros e exige confirmação.",
                color=TEXT_SECONDARY, font_size="0.75rem",
            ),
            _confirm_panel(),
            rx.cond(S.bulk_error != "",
                    rx.callout(S.bulk_error, icon="triangle_alert", color_scheme="red", width="100%"),
                    rx.box()),
            rx.cond(S.bulk_message != "",
                    rx.callout(S.bulk_message, icon="check", color_scheme="green", width="100%"),
                    rx.box()),
            spacing="3", align="stretch",
        ),
        background=SURFACE, border=f"1px solid {BORDER}",
        border_radius="12px", padding="1rem", width="100%",
    )


def _meta_row(meta) -> rx.Component:
    return rx.box(
        rx.grid(
            rx.hstack(
                rx.checkbox(checked=meta["selected"],
                            on_change=lambda checked: S.bulk_toggle(meta["codigo"], checked), size="2"),
                rx.box(
                    rx.text(meta["codigo"], font_family=FONT_FAMILY_SECUNDARY,
                            font_weight="700", font_size="1.03rem", color=BLUE),
                    background=BLUE_LIGHT, padding="0.45rem 0.7rem",
                    border_radius="8px", flex_shrink="0",
                ),
                rx.vstack(
                    rx.text(meta["titulo"], font_weight="650", font_size="0.84rem",
                            color=TEXT_PRIMARY),
                    rx.text(meta["eixo"], font_size="0.73rem", color=TEXT_SECONDARY),
                    align="start", spacing="1", min_width="0",
                ),
                align="center", spacing="3", width="100%",
            ),
            rx.vstack(
                rx.badge(meta["status"], variant="soft",
                         color_scheme=rx.cond(meta["status"] == "Publicado", "green",
                         rx.cond(meta["status"] == "Não publicado", "gray", "orange"))),
                rx.text("Publicados: ", meta["published_fields"], " campos",
                        font_size="0.74rem", color=TEXT_SECONDARY),
                rx.text("Pendentes: ", meta["pending_fields"], " campos",
                        font_size="0.74rem", color=TEXT_SECONDARY),
                rx.cond(meta["conflitos"] != "0",
                        rx.badge(meta["conflitos"], " conflito(s)",
                                 color_scheme="red", variant="soft"), rx.box()),
                align="start", spacing="1",
            ),
            rx.vstack(
                rx.text("Origem no rascunho", font_size="0.71rem", color=TEXT_SECONDARY),
                rx.hstack(
                    rx.badge(meta["cms_fields"], " CMS", color_scheme="blue", variant="soft"),
                    rx.badge(meta["smae_fields"], " SMAE", color_scheme="gray", variant="soft"),
                    spacing="2", wrap="wrap",
                ),
                rx.text("Campo selecionado: ", meta["field_source"],
                        font_size="0.75rem", color=TEXT_PRIMARY),
                rx.badge(meta["field_status"], variant="soft", color_scheme=rx.cond(
                    meta["field_status"] == "Publicado", "green",
                    rx.cond(meta["field_status"] == "Pendente", "orange", "gray"))),
                align="start", spacing="1",
            ),
            rx.vstack(
                rx.link(rx.hstack("Abrir ficha", rx.icon(tag="arrow_up_right", size=14),
                                  spacing="1", align="center"),
                        href=meta["url"], font_size="0.76rem", color=BLUE,
                        text_decoration="none", font_weight="600"),
                align="end", justify="center", height="100%",
            ),
            columns={"initial": "1", "md": "2", "xl": "4"},
            spacing="4", width="100%", align_items="center",
        ),
        rx.cond(
            S.bulk_field != "__all__",
            rx.box(
                rx.grid(
                    rx.vstack(
                        rx.text("Publicado no site", color=TEXT_SECONDARY, font_size="0.71rem"),
                        rx.text(meta["field_published_preview"], font_size="0.77rem",
                                color=TEXT_PRIMARY, word_break="break-word"),
                        spacing="1", align="start",
                    ),
                    rx.vstack(
                        rx.text("Rascunho", color=TEXT_SECONDARY, font_size="0.71rem"),
                        rx.text(meta["field_draft_preview"], font_size="0.77rem",
                                color=TEXT_PRIMARY, word_break="break-word"),
                        spacing="1", align="start",
                    ),
                    rx.vstack(
                        rx.text("Origem publicada", font_size="0.71rem", color=TEXT_SECONDARY),
                        rx.text(meta["field_published_source"], font_size="0.77rem",
                                color=TEXT_PRIMARY),
                        rx.text("Valor SMAE disponível: ", meta["field_smae_available"],
                                font_size="0.72rem", color=TEXT_SECONDARY),
                        spacing="1", align="start",
                    ),
                    columns={"initial": "1", "md": "3"}, spacing="3", width="100%",
                ),
                background=GRAY_LIGHT, border_radius="8px", padding="0.75rem",
                margin_top="0.75rem", width="100%",
            ),
            rx.box(),
        ),
        width="100%", padding="0.95rem 1rem",
        border_bottom=f"1px solid {BORDER}",
        background=rx.cond(meta["selected"], BLUE_LIGHT, SURFACE),
    )


def _metas_list() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.vstack(
                    rx.heading("Metas cadastradas", font_size="1.07rem", color=TEXT_PRIMARY),
                    rx.text("Encontradas: ", S.bulk_visible_count, " • Página ",
                            S.bulk_page, " de ", S.bulk_page_count,
                            font_size="0.77rem", color=TEXT_SECONDARY),
                    spacing="1", align="start",
                ),
                rx.spacer(),
                rx.hstack(
                    rx.button("Selecionar página", on_click=S.bulk_select_page,
                              variant="outline", size="2"),
                    rx.button("Selecionar todas as filtradas", on_click=S.bulk_select_visible,
                              variant="outline", size="2"),
                    rx.button("Limpar seleção", on_click=S.bulk_clear_selection,
                              variant="ghost", size="2"),
                    spacing="2", wrap="wrap",
                ),
                align="center", width="100%", spacing="3", wrap="wrap",
            ),
            rx.cond(S.list_error != "",
                    rx.callout(S.list_error, icon="triangle_alert", color_scheme="red", width="100%"),
                    rx.box()),
            rx.cond(
                S.list_loading,
                rx.center(rx.spinner(size="3"), width="100%", min_height="190px"),
                rx.cond(
                    S.bulk_visible_count > 0,
                    rx.box(rx.foreach(S.paged_metas, _meta_row),
                           border=f"1px solid {BORDER}", border_radius="10px",
                           overflow="hidden", width="100%"),
                    rx.center(rx.text("Nenhuma meta encontrada. Ajuste os filtros ou a busca.",
                                      color=TEXT_SECONDARY, font_size="0.85rem"),
                              min_height="110px", width="100%"),
                ),
            ),
            rx.hstack(
                rx.text("A seleção pode incluir metas de outras páginas.",
                        font_size="0.73rem", color=TEXT_SECONDARY),
                rx.spacer(),
                rx.button(rx.icon(tag="chevron_left", size=16), "Anterior",
                          on_click=S.bulk_prev_page, variant="outline", size="2",
                          disabled=S.bulk_page <= 1),
                rx.text(S.bulk_page, " / ", S.bulk_page_count,
                        font_size="0.79rem", color=TEXT_PRIMARY),
                rx.button("Próxima", rx.icon(tag="chevron_right", size=16),
                          on_click=S.bulk_next_page, variant="outline", size="2",
                          disabled=S.bulk_page >= S.bulk_page_count),
                align="center", width="100%", spacing="2", wrap="wrap",
            ),
            spacing="3", width="100%", align="stretch",
        ),
        background=SURFACE, border=f"1px solid {BORDER}",
        border_radius="12px", padding="1rem", width="100%",
    )


def metas_cms_content() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.vstack(
                rx.text("SITE / METAS", color=BLUE, font_size="0.7rem",
                        font_weight="700", letter_spacing="0.07em"),
                rx.heading("Fichas das Metas", size="7", color=TEXT_PRIMARY,
                           font_family=FONT_FAMILY_SECUNDARY),
                rx.text("Veja o que está publicado, compare as origens SMAE/CMS "
                        "e gerencie várias metas em uma só tela.",
                        color=TEXT_SECONDARY, font_family=FONT_FAMILY_PRIMARY,
                        font_size="0.86rem"),
                spacing="2", align="start",
            ),
            rx.spacer(),
            rx.hstack(
                rx.link(rx.button(rx.icon(tag="chart_no_axes_combined", size=14),
                                  "Visão Geral", background="#272361",
                                  color="white", cursor="pointer"),
                        href="/admin/site/metas/visao-geral", text_decoration="none"),
                rx.link(rx.button(rx.icon(tag="arrow_left", size=14), "Site",
                                  variant="outline", cursor="pointer"),
                        href="/admin/site", text_decoration="none"),
                spacing="2", align="center",
            ),
            width="100%", align="center", wrap="wrap", spacing="3",
        ),
        _summary(),
        _filters(),
        _actions(),
        _metas_list(),
        spacing="4", width="100%", max_width="1440px", margin="0 auto",
        align="stretch", padding_bottom="4rem",
    )


def metas_cms_page() -> rx.Component:
    return admin_layout(metas_cms_content())
