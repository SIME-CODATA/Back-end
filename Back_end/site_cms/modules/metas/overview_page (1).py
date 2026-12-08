import reflex as rx

from Back_end.interface.layouts.admin_layout import (
    admin_layout,
)
from Back_end.interface.theme.semantic import (
    BORDER,
    SURFACE,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from Back_end.interface.theme.typography import (
    FONT_FAMILY_PRIMARY,
    FONT_FAMILY_SECUNDARY,
)
from Back_end.site_cms.modules.metas.overview_state import (
    MetaOverviewCmsState,
)


def _field_label(
    label: str,
) -> rx.Component:
    return rx.text(
        label,
        color=TEXT_PRIMARY,
        font_family=(
            FONT_FAMILY_PRIMARY
        ),
        font_size="0.76rem",
        font_weight="600",
    )



def _icon_image(
    item,
    size: str = "26px",
) -> rx.Component:
    return rx.tooltip(
        rx.image(
            src=item["url"],
            alt=item["alt_text"],
            width=size,
            height=size,
            object_fit="contain",
            border_radius="5px",
        ),
        content=item["name"],
    )


def _icon_strip(
    icons,
    fallback_icon: str = "image",
) -> rx.Component:
    return rx.cond(
        icons.length() > 0,
        rx.hstack(
            rx.foreach(
                icons,
                _icon_image,
            ),
            spacing="2",
            wrap="wrap",
            align="center",
        ),
        rx.icon(
            tag=fallback_icon,
            size=22,
            color="#60C3D5",
        ),
    )


def _preview_axis_row(
    item,
) -> rx.Component:
    return rx.hstack(
        rx.badge(
            item["name"],
            variant="solid",
            background=item["color"],
            color="white",
            border_radius="999px",
        ),
        rx.spacer(),
        rx.text(
            item["meta_count"],
            " metas",
            color=item["color"],
            font_weight="700",
            font_size="0.78rem",
        ),
        width="100%",
        align="center",
    )


def _monitor_stat(
    value,
    label,
    icons,
) -> rx.Component:
    return rx.hstack(
        rx.text(
            value,
            color="#0088B3",
            font_size="2.25rem",
            font_weight="300",
            line_height="1",
            min_width="76px",
        ),
        _icon_strip(
            icons,
            "trending_up",
        ),
        rx.text(
            label,
            color="#68747C",
            font_size="0.74rem",
            line_height="1.2",
        ),
        width="100%",
        align="center",
        spacing="2",
        padding_y="0.55rem",
        border_top="1px solid #D6E0E5",
    )


def _overview_preview() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.vstack(
                    rx.text(
                        "PRÉ-VISUALIZAÇÃO",
                        color="#1281AA",
                        font_size="0.72rem",
                        font_weight="700",
                        letter_spacing="0.08em",
                    ),
                    rx.heading(
                        "Painel da Visão Geral",
                        size="5",
                        color=TEXT_PRIMARY,
                    ),
                    rx.text(
                        "Os números continuam vindo do SMAE/CMS. "
                        "Aqui você visualiza textos, ícones e organização.",
                        color=TEXT_SECONDARY,
                        font_size="0.74rem",
                    ),
                    spacing="1",
                    align="start",
                ),
                rx.spacer(),
                rx.badge(
                    "Preview",
                    color_scheme="cyan",
                    variant="soft",
                ),
                width="100%",
                align="center",
            ),

            rx.box(
                rx.grid(
                    rx.vstack(
                        rx.grid(
                            rx.box(
                                rx.vstack(
                                    rx.hstack(
                                        rx.text(
                                            MetaOverviewCmsState
                                            .total_card_title,
                                            color="#60C3D5",
                                            font_weight="700",
                                            font_size="0.95rem",
                                        ),
                                        rx.spacer(),
                                        _icon_strip(
                                            MetaOverviewCmsState
                                            .total_icons,
                                            "target",
                                        ),
                                        width="100%",
                                        align="center",
                                    ),
                                    rx.text(
                                        MetaOverviewCmsState
                                        .total_card_subtitle,
                                        color="#6E7981",
                                        font_size="0.72rem",
                                    ),
                                    rx.center(
                                        rx.text(
                                            MetaOverviewCmsState
                                            .total_metas,
                                            color="#29245F",
                                            font_size="4.2rem",
                                            font_weight="700",
                                            line_height="1",
                                        ),
                                        width="100%",
                                        flex="1",
                                    ),
                                    rx.text(
                                        "orçamento: R$ ",
                                        MetaOverviewCmsState
                                        .total_budget,
                                        color="#4F555C",
                                        font_size="0.7rem",
                                        border_top="1px solid #D9E0E3",
                                        padding_top="0.4rem",
                                    ),
                                    spacing="2",
                                    align="stretch",
                                    height="100%",
                                ),
                                background="white",
                                border_radius="14px",
                                padding="0.9rem",
                                min_height="205px",
                            ),
                            rx.box(
                                rx.vstack(
                                    rx.hstack(
                                        rx.text(
                                            "EIXOS",
                                            color="#60C3D5",
                                            font_weight="700",
                                            font_size="0.95rem",
                                        ),
                                        rx.spacer(),
                                        rx.icon(
                                            tag="sliders_horizontal",
                                            color="#60C3D5",
                                            size=21,
                                        ),
                                        width="100%",
                                    ),
                                    rx.vstack(
                                        rx.foreach(
                                            MetaOverviewCmsState
                                            .axes_budget,
                                            _preview_axis_row,
                                        ),
                                        spacing="2",
                                        width="100%",
                                    ),
                                    rx.text(
                                        MetaOverviewCmsState
                                        .axis_universo_description,
                                        color="#637079",
                                        font_size="0.72rem",
                                        line_height="1.25",
                                    ),
                                    _icon_strip(
                                        MetaOverviewCmsState
                                        .axis_universo_icons,
                                        "tree_pine",
                                    ),
                                    spacing="3",
                                    align="stretch",
                                ),
                                background="white",
                                border_radius="14px",
                                padding="0.9rem",
                                min_height="205px",
                            ),
                            columns={
                                "initial": "1",
                                "md": "2",
                            },
                            spacing="3",
                            width="100%",
                        ),
                        rx.hstack(
                            _icon_strip(
                                MetaOverviewCmsState
                                .commitment_icons,
                                "circle_dollar_sign",
                            ),
                            rx.text(
                                MetaOverviewCmsState
                                .preview_committed,
                                color="white",
                                font_size="1.35rem",
                                font_weight="700",
                            ),
                            rx.text(
                                MetaOverviewCmsState
                                .commitment_label,
                                color="#F3FAFF",
                                font_size="0.76rem",
                            ),
                            width="100%",
                            align="center",
                            spacing="3",
                            padding_y="0.6rem",
                            border_top="1px solid #BCD5E2",
                            border_bottom="1px solid #BCD5E2",
                        ),
                        spacing="3",
                        align="stretch",
                    ),

                    rx.box(
                        rx.vstack(
                            rx.hstack(
                                rx.text(
                                    MetaOverviewCmsState
                                    .monitor_title,
                                    color="#61C2D5",
                                    font_weight="700",
                                    font_size="1.1rem",
                                ),
                                rx.spacer(),
                                rx.vstack(
                                    rx.text(
                                        "Atualização",
                                        color="#777",
                                        font_size="0.55rem",
                                    ),
                                    rx.text(
                                        MetaOverviewCmsState
                                        .updated_label,
                                        color="#555",
                                        font_size="0.62rem",
                                        font_weight="700",
                                    ),
                                    spacing="0",
                                    align="end",
                                ),
                                _icon_strip(
                                    MetaOverviewCmsState
                                    .monitor_header_icons,
                                    "sliders_horizontal",
                                ),
                                width="100%",
                                align="center",
                            ),
                            rx.grid(
                                rx.vstack(
                                    _monitor_stat(
                                        MetaOverviewCmsState
                                        .preview_more50,
                                        MetaOverviewCmsState
                                        .monitor_more50_label,
                                        MetaOverviewCmsState
                                        .monitor_more50_icons,
                                    ),
                                    _monitor_stat(
                                        MetaOverviewCmsState
                                        .preview_progress,
                                        MetaOverviewCmsState
                                        .monitor_progress_label,
                                        MetaOverviewCmsState
                                        .monitor_progress_icons,
                                    ),
                                    _monitor_stat(
                                        MetaOverviewCmsState
                                        .preview_actions,
                                        MetaOverviewCmsState
                                        .monitor_actions_label,
                                        MetaOverviewCmsState
                                        .monitor_actions_icons,
                                    ),
                                    spacing="0",
                                    align="stretch",
                                ),
                                rx.vstack(
                                    rx.hstack(
                                        rx.text(
                                            MetaOverviewCmsState
                                            .preview_reached,
                                            color="#29245F",
                                            font_size="3.4rem",
                                            font_weight="700",
                                        ),
                                        _icon_strip(
                                            MetaOverviewCmsState
                                            .monitor_reached_icons,
                                            "calendar_check_2",
                                        ),
                                        rx.text(
                                            MetaOverviewCmsState
                                            .monitor_reached_label,
                                            color="#29245F",
                                            font_size="0.72rem",
                                            font_weight="600",
                                        ),
                                        align="center",
                                        spacing="2",
                                    ),
                                    rx.center(
                                        rx.vstack(
                                            rx.text(
                                                MetaOverviewCmsState
                                                .preview_execution,
                                                color="#29245F",
                                                font_size="2.7rem",
                                                font_weight="700",
                                            ),
                                            _icon_strip(
                                                MetaOverviewCmsState
                                                .monitor_execution_icons,
                                                "gauge",
                                            ),
                                            rx.text(
                                                MetaOverviewCmsState
                                                .monitor_execution_label,
                                                color="#29245F",
                                                font_size="0.72rem",
                                            ),
                                            spacing="1",
                                            align="center",
                                        ),
                                        width="100%",
                                        flex="1",
                                        border_top="1px solid #D6E0E5",
                                        padding_top="0.8rem",
                                    ),
                                    spacing="3",
                                    align="stretch",
                                ),
                                columns={
                                    "initial": "1",
                                    "md": "2",
                                },
                                spacing="4",
                                width="100%",
                            ),
                            spacing="4",
                            align="stretch",
                        ),
                        background="white",
                        border="1px solid #D7E0E4",
                        border_radius="15px",
                        padding="1rem",
                        min_height="300px",
                    ),

                    columns={
                        "initial": "1",
                        "xl": "2",
                    },
                    spacing="4",
                    width="100%",
                    align_items="center",
                ),
                background=(
                    "linear-gradient(100deg, "
                    "#29245F 0%, #355D87 54%, #65C2D2 100%)"
                ),
                border_radius="16px",
                padding="1rem",
                width="100%",
            ),

            spacing="4",
            width="100%",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="14px",
        padding="1.2rem",
        width="100%",
    )


def _icon_chip(
    item,
    index,
    target: str,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.image(
                src=item["url"],
                alt=item["alt_text"],
                width="38px",
                height="38px",
                object_fit="contain",
            ),
            rx.text(
                item["name"],
                color=TEXT_SECONDARY,
                font_size="0.6rem",
                max_width="90px",
                overflow="hidden",
                text_overflow="ellipsis",
                white_space="nowrap",
            ),
            rx.hstack(
                rx.button(
                    rx.icon(
                        tag="chevron_left",
                        size=12,
                    ),
                    size="1",
                    variant="ghost",
                    on_click=lambda: (
                        MetaOverviewCmsState
                        .move_icon(
                            target,
                            index,
                            -1,
                        )
                    ),
                ),
                rx.button(
                    rx.icon(
                        tag="chevron_right",
                        size=12,
                    ),
                    size="1",
                    variant="ghost",
                    on_click=lambda: (
                        MetaOverviewCmsState
                        .move_icon(
                            target,
                            index,
                            1,
                        )
                    ),
                ),
                rx.button(
                    rx.icon(
                        tag="x",
                        size=12,
                    ),
                    size="1",
                    variant="ghost",
                    color_scheme="red",
                    on_click=lambda: (
                        MetaOverviewCmsState
                        .remove_icon(
                            target,
                            index,
                        )
                    ),
                ),
                spacing="1",
            ),
            spacing="1",
            align="center",
        ),
        border=f"1px solid {BORDER}",
        border_radius="9px",
        padding="0.45rem",
        min_width="86px",
    )


def _icon_editor(
    label: str,
    icons,
    target: str,
) -> rx.Component:
    return rx.vstack(
        rx.hstack(
            _field_label(
                label
            ),
            rx.spacer(),
            rx.button(
                rx.icon(
                    tag="plus",
                    size=13,
                ),
                "Adicionar ícone",
                size="1",
                variant="soft",
                on_click=(
                    MetaOverviewCmsState
                    .open_media_picker(
                        target
                    )
                ),
            ),
            width="100%",
            align="center",
        ),
        rx.hstack(
            rx.foreach(
                icons,
                lambda item, index: (
                    _icon_chip(
                        item,
                        index,
                        target,
                    )
                ),
            ),
            spacing="2",
            wrap="wrap",
            width="100%",
        ),
        spacing="2",
        width="100%",
        align="stretch",
    )


def _axis_presentation_box(
    title: str,
    axis_key: str,
    value,
    icons,
    target: str,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.heading(
                title,
                size="3",
                color=TEXT_PRIMARY,
            ),
            rx.text_area(
                value=value,
                on_change=lambda text: (
                    MetaOverviewCmsState
                    .set_axis_description(
                        axis_key,
                        text,
                    )
                ),
                placeholder="Descrição exibida no painel",
                min_height="76px",
                width="100%",
            ),
            _icon_editor(
                "Ícones do eixo",
                icons,
                target,
            ),
            spacing="3",
            align="stretch",
        ),
        border=f"1px solid {BORDER}",
        border_radius="10px",
        padding="0.9rem",
        width="100%",
    )


def _presentation_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.vstack(
                rx.heading(
                    "Aparência e textos do painel",
                    size="5",
                    color=TEXT_PRIMARY,
                ),
                rx.text(
                    "Edite os textos do layout e associe quantos ícones "
                    "forem necessários. Os números continuam ligados "
                    "às fontes atuais do CMS/SMAE.",
                    color=TEXT_SECONDARY,
                    font_size="0.74rem",
                ),
                spacing="1",
                align="start",
            ),

            rx.grid(
                rx.vstack(
                    _field_label(
                        "Atualização exibida"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .updated_label
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_updated_label
                        ),
                        placeholder="Ex.: SET.2026",
                    ),
                    spacing="1",
                    align="stretch",
                ),
                rx.vstack(
                    _field_label(
                        "Título do card Total"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .total_card_title
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_total_card_title
                        ),
                    ),
                    spacing="1",
                    align="stretch",
                ),
                rx.vstack(
                    _field_label(
                        "Subtítulo do card Total"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .total_card_subtitle
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_total_card_subtitle
                        ),
                    ),
                    spacing="1",
                    align="stretch",
                ),
                columns={
                    "initial": "1",
                    "md": "3",
                },
                spacing="3",
                width="100%",
            ),

            _icon_editor(
                "Ícones do card Total de metas",
                MetaOverviewCmsState
                .total_icons,
                "total",
            ),

            rx.heading(
                "Eixos",
                size="4",
                color=TEXT_PRIMARY,
            ),
            rx.grid(
                _axis_presentation_box(
                    "Universo SP",
                    "universo",
                    MetaOverviewCmsState
                    .axis_universo_description,
                    MetaOverviewCmsState
                    .axis_universo_icons,
                    "axis_universo",
                ),
                _axis_presentation_box(
                    "Viver São Paulo",
                    "viver",
                    MetaOverviewCmsState
                    .axis_viver_description,
                    MetaOverviewCmsState
                    .axis_viver_icons,
                    "axis_viver",
                ),
                _axis_presentation_box(
                    "Cidade Empreendedora",
                    "cidade",
                    MetaOverviewCmsState
                    .axis_cidade_description,
                    MetaOverviewCmsState
                    .axis_cidade_icons,
                    "axis_cidade",
                ),
                _axis_presentation_box(
                    "Capital do Futuro",
                    "capital",
                    MetaOverviewCmsState
                    .axis_capital_description,
                    MetaOverviewCmsState
                    .axis_capital_icons,
                    "axis_capital",
                ),
                columns={
                    "initial": "1",
                    "lg": "2",
                },
                spacing="3",
                width="100%",
            ),

            rx.heading(
                "Faixa de recursos empenhados",
                size="4",
                color=TEXT_PRIMARY,
            ),
            rx.input(
                value=(
                    MetaOverviewCmsState
                    .commitment_label
                ),
                on_change=(
                    MetaOverviewCmsState
                    .set_commitment_label
                ),
                placeholder=(
                    "Ex.: recursos empenhados até setembro de 2026"
                ),
                width="100%",
            ),
            _icon_editor(
                "Ícones da faixa",
                MetaOverviewCmsState
                .commitment_icons,
                "commitment",
            ),

            rx.heading(
                "Painel de monitoramento",
                size="4",
                color=TEXT_PRIMARY,
            ),
            rx.input(
                value=(
                    MetaOverviewCmsState
                    .monitor_title
                ),
                on_change=(
                    MetaOverviewCmsState
                    .set_monitor_title
                ),
                width="100%",
            ),
            _icon_editor(
                "Ícones do cabeçalho",
                MetaOverviewCmsState
                .monitor_header_icons,
                "monitor_header",
            ),

            rx.grid(
                rx.vstack(
                    _field_label(
                        "Mais de 50% de execução"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .monitor_more50_label
                        ),
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .set_monitor_label(
                                "more50",
                                value,
                            )
                        ),
                    ),
                    _icon_editor(
                        "Ícones",
                        MetaOverviewCmsState
                        .monitor_more50_icons,
                        "more50",
                    ),
                    align="stretch",
                    spacing="2",
                ),
                rx.vstack(
                    _field_label(
                        "Em progresso / atingidas"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .monitor_progress_label
                        ),
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .set_monitor_label(
                                "progress",
                                value,
                            )
                        ),
                    ),
                    _icon_editor(
                        "Ícones",
                        MetaOverviewCmsState
                        .monitor_progress_icons,
                        "progress",
                    ),
                    align="stretch",
                    spacing="2",
                ),
                rx.vstack(
                    _field_label(
                        "Ações estratégicas"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .monitor_actions_label
                        ),
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .set_monitor_label(
                                "actions",
                                value,
                            )
                        ),
                    ),
                    _icon_editor(
                        "Ícones",
                        MetaOverviewCmsState
                        .monitor_actions_icons,
                        "actions",
                    ),
                    align="stretch",
                    spacing="2",
                ),
                rx.vstack(
                    _field_label(
                        "Metas atingidas"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .monitor_reached_label
                        ),
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .set_monitor_label(
                                "reached",
                                value,
                            )
                        ),
                    ),
                    _icon_editor(
                        "Ícones",
                        MetaOverviewCmsState
                        .monitor_reached_icons,
                        "reached",
                    ),
                    align="stretch",
                    spacing="2",
                ),
                rx.vstack(
                    _field_label(
                        "Execução total"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .monitor_execution_label
                        ),
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .set_monitor_label(
                                "execution",
                                value,
                            )
                        ),
                    ),
                    _icon_editor(
                        "Ícones",
                        MetaOverviewCmsState
                        .monitor_execution_icons,
                        "execution",
                    ),
                    align="stretch",
                    spacing="2",
                ),
                columns={
                    "initial": "1",
                    "md": "2",
                },
                spacing="3",
                width="100%",
            ),

            spacing="4",
            width="100%",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="12px",
        padding="1.2rem",
        width="100%",
    )



def _editable_text(
    label: str,
    value,
    on_change,
    *,
    placeholder: str = "",
    width: str = "100%",
) -> rx.Component:
    return rx.vstack(
        _field_label(label),
        rx.input(
            value=value,
            on_change=on_change,
            placeholder=placeholder,
            width=width,
        ),
        spacing="1",
        align="stretch",
        width=width,
    )


def _visual_block_header(
    number: str,
    title: str,
    description: str,
    icon: str,
) -> rx.Component:
    return rx.hstack(
        rx.center(
            rx.text(
                number,
                color="white",
                font_weight="700",
                font_size="0.85rem",
            ),
            width="34px",
            height="34px",
            border_radius="50%",
            background="#1281AA",
            flex_shrink="0",
        ),
        rx.vstack(
            rx.hstack(
                rx.icon(
                    tag=icon,
                    size=17,
                    color="#1281AA",
                ),
                rx.heading(
                    title,
                    size="4",
                    color=TEXT_PRIMARY,
                ),
                spacing="2",
                align="center",
            ),
            rx.text(
                description,
                color=TEXT_SECONDARY,
                font_size="0.72rem",
                line_height="1.35",
            ),
            spacing="1",
            align="start",
        ),
        width="100%",
        align="start",
        spacing="3",
    )


def _figma_shell(
    *children,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            *children,
            spacing="4",
            align="stretch",
            width="100%",
        ),
        background=(
            "linear-gradient(105deg, "
            "#29245F 0%, #355D87 58%, #65C2D2 100%)"
        ),
        border_radius="16px",
        padding="1rem",
        width="100%",
    )


def _block_total_metas() -> rx.Component:
    return rx.box(
        rx.vstack(
            _visual_block_header(
                "1",
                "Total de Metas",
                "Edite o primeiro card vendo praticamente o mesmo "
                "resultado que aparece no site.",
                "target",
            ),
            rx.grid(
                _editable_text(
                    "Título",
                    MetaOverviewCmsState.total_card_title,
                    MetaOverviewCmsState.set_total_card_title,
                ),
                _editable_text(
                    "Subtítulo",
                    MetaOverviewCmsState.total_card_subtitle,
                    MetaOverviewCmsState.set_total_card_subtitle,
                ),
                columns={
                    "initial": "1",
                    "md": "2",
                },
                spacing="3",
                width="100%",
            ),
            _icon_editor(
                "Ícones exibidos no topo do card",
                MetaOverviewCmsState.total_icons,
                "total",
            ),
            _figma_shell(
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.text(
                                MetaOverviewCmsState.total_card_title,
                                color="#60C3D5",
                                font_weight="700",
                                font_size="1.15rem",
                            ),
                            rx.spacer(),
                            _icon_strip(
                                MetaOverviewCmsState.total_icons,
                                "target",
                            ),
                            width="100%",
                            align="center",
                        ),
                        rx.text(
                            MetaOverviewCmsState.total_card_subtitle,
                            color="#6E7981",
                            font_size="0.8rem",
                        ),
                        rx.center(
                            rx.text(
                                MetaOverviewCmsState.total_metas,
                                color="#29245F",
                                font_size="5.4rem",
                                font_weight="700",
                                line_height="1",
                            ),
                            width="100%",
                            padding_y="0.6rem",
                        ),
                        rx.hstack(
                            rx.icon(
                                tag="circle_dollar_sign",
                                size=16,
                                color="#40BFD1",
                            ),
                            rx.text(
                                "orçamento: R$ ",
                                MetaOverviewCmsState.total_budget,
                                color="#4F555C",
                                font_size="0.75rem",
                            ),
                            width="100%",
                            padding_top="0.45rem",
                            border_top="1px solid #D9E0E3",
                        ),
                        spacing="2",
                        align="stretch",
                    ),
                    background="white",
                    border_radius="14px",
                    padding="1rem",
                    width={
                        "initial": "100%",
                        "md": "320px",
                    },
                    min_height="245px",
                    box_shadow="0 2px 5px rgba(24,37,54,.08)",
                ),
            ),
            rx.callout(
                "O total e o orçamento continuam seguindo a fonte "
                "selecionada no CMS. Para trocar a fonte ou editar "
                "números manualmente, use Configurações avançadas.",
                icon="info",
                color_scheme="blue",
                width="100%",
            ),
            spacing="4",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="14px",
        padding="1.2rem",
        width="100%",
    )


def _axis_visual_editor(
    *,
    title: str,
    axis_key: str,
    color,
    description,
    icons,
    target: str,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.badge(
                    title,
                    variant="solid",
                    background=color,
                    color="white",
                    border_radius="999px",
                ),
                rx.spacer(),
                rx.button(
                    rx.icon(
                        tag="chevron_up",
                        size=13,
                    ),
                    "Subir",
                    size="1",
                    variant="soft",
                    on_click=(
                        MetaOverviewCmsState.move_axis(
                            axis_key,
                            -1,
                        )
                    ),
                ),
                rx.button(
                    rx.icon(
                        tag="chevron_down",
                        size=13,
                    ),
                    "Descer",
                    size="1",
                    variant="soft",
                    on_click=(
                        MetaOverviewCmsState.move_axis(
                            axis_key,
                            1,
                        )
                    ),
                ),
                width="100%",
                align="center",
                wrap="wrap",
            ),
            rx.grid(
                rx.vstack(
                    _field_label("Cor do eixo"),
                    rx.hstack(
                        rx.input(
                            type="color",
                            value=color,
                            on_change=lambda value: (
                                MetaOverviewCmsState.set_axis_color(
                                    axis_key,
                                    value,
                                )
                            ),
                            width="62px",
                            padding="0.15rem",
                        ),
                        rx.input(
                            value=color,
                            on_change=lambda value: (
                                MetaOverviewCmsState.set_axis_color(
                                    axis_key,
                                    value,
                                )
                            ),
                            width="100%",
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    align="stretch",
                ),
                rx.vstack(
                    _field_label("Descrição"),
                    rx.text_area(
                        value=description,
                        on_change=lambda value: (
                            MetaOverviewCmsState.set_axis_description(
                                axis_key,
                                value,
                            )
                        ),
                        min_height="78px",
                        width="100%",
                    ),
                    spacing="1",
                    align="stretch",
                ),
                columns={
                    "initial": "1",
                    "md": "2",
                },
                spacing="3",
                width="100%",
            ),
            _icon_editor(
                "Ícones do eixo",
                icons,
                target,
            ),
            spacing="3",
            align="stretch",
        ),
        background=rx.color_mode_cond(
            "#FFFFFF",
            "#17223B",
        ),
        border=f"1px solid {BORDER}",
        border_left_width="5px",
        border_left_style="solid",
        border_left_color=color,
        border_radius="11px",
        padding="0.9rem",
        width="100%",
    )


def _block_eixos() -> rx.Component:
    return rx.box(
        rx.vstack(
            _visual_block_header(
                "2",
                "Eixos e Recursos Empenhados",
                "Mude cor, descrição, ícones e a ordem em que os "
                "eixos aparecem. Os números continuam vinculados "
                "ao orçamento das metas.",
                "sliders_horizontal",
            ),
            rx.callout(
                MetaOverviewCmsState.axis_order_label,
                icon="list_ordered",
                color_scheme="cyan",
                width="100%",
            ),
            rx.grid(
                _axis_visual_editor(
                    title="Universo SP",
                    axis_key="universo",
                    color=MetaOverviewCmsState.axis_universo_color,
                    description=(
                        MetaOverviewCmsState.axis_universo_description
                    ),
                    icons=MetaOverviewCmsState.axis_universo_icons,
                    target="axis_universo",
                ),
                _axis_visual_editor(
                    title="Viver São Paulo",
                    axis_key="viver",
                    color=MetaOverviewCmsState.axis_viver_color,
                    description=(
                        MetaOverviewCmsState.axis_viver_description
                    ),
                    icons=MetaOverviewCmsState.axis_viver_icons,
                    target="axis_viver",
                ),
                _axis_visual_editor(
                    title="Cidade Empreendedora",
                    axis_key="cidade",
                    color=MetaOverviewCmsState.axis_cidade_color,
                    description=(
                        MetaOverviewCmsState.axis_cidade_description
                    ),
                    icons=MetaOverviewCmsState.axis_cidade_icons,
                    target="axis_cidade",
                ),
                _axis_visual_editor(
                    title="Capital do Futuro",
                    axis_key="capital",
                    color=MetaOverviewCmsState.axis_capital_color,
                    description=(
                        MetaOverviewCmsState.axis_capital_description
                    ),
                    icons=MetaOverviewCmsState.axis_capital_icons,
                    target="axis_capital",
                ),
                columns={
                    "initial": "1",
                    "xl": "2",
                },
                spacing="3",
                width="100%",
            ),
            rx.vstack(
                _field_label(
                    "Texto da faixa de recursos empenhados"
                ),
                rx.input(
                    value=MetaOverviewCmsState.commitment_label,
                    on_change=MetaOverviewCmsState.set_commitment_label,
                    width="100%",
                ),
                _icon_editor(
                    "Ícones da faixa",
                    MetaOverviewCmsState.commitment_icons,
                    "commitment",
                ),
                _field_label(
                    "Valor exibido em recursos empenhados"
                ),
                rx.input(
                    value=MetaOverviewCmsState.preview_committed,
                    on_change=lambda value: (
                        MetaOverviewCmsState.set_metric_value(
                            "committed",
                            value,
                        )
                    ),
                    placeholder="Ex.: R$ 48,8 bi",
                    width="100%",
                ),
                spacing="2",
                align="stretch",
                width="100%",
            ),
            _figma_shell(
                rx.grid(
                    rx.box(
                        rx.vstack(
                            rx.hstack(
                                rx.text(
                                    "EIXOS",
                                    color="#60C3D5",
                                    font_weight="700",
                                    font_size="1.15rem",
                                ),
                                rx.spacer(),
                                rx.icon(
                                    tag="sliders_horizontal",
                                    size=20,
                                    color="#60C3D5",
                                ),
                                width="100%",
                            ),
                            rx.vstack(
                                rx.hstack(
                                    rx.badge(
                                        "UNIVERSO SP",
                                        background=(
                                            MetaOverviewCmsState
                                            .axis_universo_color
                                        ),
                                        color="white",
                                    ),
                                    rx.spacer(),
                                    _icon_strip(
                                        MetaOverviewCmsState
                                        .axis_universo_icons,
                                        "tree_pine",
                                    ),
                                    width="100%",
                                ),
                                rx.text(
                                    MetaOverviewCmsState
                                    .axis_universo_description,
                                    color="#637079",
                                    font_size="0.74rem",
                                ),
                                rx.text(
                                    MetaOverviewCmsState.total_metas,
                                    " metas no total do programa",
                                    color="#62666B",
                                    font_size="0.7rem",
                                ),
                                spacing="2",
                                align="stretch",
                            ),
                            spacing="3",
                            align="stretch",
                        ),
                        background="white",
                        border_radius="14px",
                        padding="1rem",
                        min_height="220px",
                    ),
                    rx.box(
                        rx.vstack(
                            rx.text(
                                "ORDEM DOS EIXOS",
                                color="#60C3D5",
                                font_weight="700",
                                font_size="0.92rem",
                            ),
                            rx.text(
                                MetaOverviewCmsState.axis_order_label,
                                color="#637079",
                                font_size="0.78rem",
                                line_height="1.45",
                            ),
                            rx.text(
                                "As quantidades e orçamentos de cada eixo "
                                "continuam vindo da fonte de orçamento.",
                                color="#7A858D",
                                font_size="0.68rem",
                            ),
                            spacing="3",
                            align="stretch",
                        ),
                        background="white",
                        border_radius="14px",
                        padding="1rem",
                        min_height="220px",
                    ),
                    columns={
                        "initial": "1",
                        "md": "2",
                    },
                    spacing="3",
                    width="100%",
                ),
                rx.hstack(
                    _icon_strip(
                        MetaOverviewCmsState.commitment_icons,
                        "circle_dollar_sign",
                    ),
                    rx.text(
                        MetaOverviewCmsState.preview_committed,
                        color="white",
                        font_size="1.4rem",
                        font_weight="700",
                    ),
                    rx.text(
                        MetaOverviewCmsState.commitment_label,
                        color="#F3FAFF",
                        font_size="0.78rem",
                    ),
                    width="100%",
                    spacing="3",
                    align="center",
                    padding_y="0.6rem",
                    border_top="1px solid #BCD5E2",
                    border_bottom="1px solid #BCD5E2",
                ),
            ),
            spacing="4",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="14px",
        padding="1.2rem",
        width="100%",
    )


def _monitor_metric_editor(
    *,
    title: str,
    value,
    value_key: str,
    label,
    label_key: str,
    icons,
    target: str,
    placeholder: str,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                title,
                color=TEXT_PRIMARY,
                font_weight="700",
                font_size="0.78rem",
            ),
            rx.grid(
                rx.vstack(
                    _field_label("Valor"),
                    rx.input(
                        value=value,
                        on_change=lambda new_value: (
                            MetaOverviewCmsState.set_metric_value(
                                value_key,
                                new_value,
                            )
                        ),
                        placeholder=placeholder,
                    ),
                    spacing="1",
                    align="stretch",
                ),
                rx.vstack(
                    _field_label("Texto"),
                    rx.input(
                        value=label,
                        on_change=lambda new_value: (
                            MetaOverviewCmsState.set_monitor_label(
                                label_key,
                                new_value,
                            )
                        ),
                    ),
                    spacing="1",
                    align="stretch",
                ),
                columns={
                    "initial": "1",
                    "md": "2",
                },
                spacing="2",
                width="100%",
            ),
            _icon_editor(
                "Ícones",
                icons,
                target,
            ),
            spacing="2",
            align="stretch",
        ),
        border=f"1px solid {BORDER}",
        border_radius="10px",
        padding="0.85rem",
        width="100%",
    )


def _block_monitoramento() -> rx.Component:
    return rx.box(
        rx.vstack(
            _visual_block_header(
                "3",
                "Painel de Monitoramento",
                "Edite os indicadores diretamente no formato em que "
                "eles aparecem no site, incluindo textos e ícones.",
                "trending_up",
            ),
            rx.grid(
                _editable_text(
                    "Título do painel",
                    MetaOverviewCmsState.monitor_title,
                    MetaOverviewCmsState.set_monitor_title,
                ),
                _editable_text(
                    "Atualização exibida",
                    MetaOverviewCmsState.updated_label,
                    MetaOverviewCmsState.set_updated_label,
                    placeholder="Ex.: SET.2026",
                ),
                columns={
                    "initial": "1",
                    "md": "2",
                },
                spacing="3",
                width="100%",
            ),
            _icon_editor(
                "Ícones do cabeçalho",
                MetaOverviewCmsState.monitor_header_icons,
                "monitor_header",
            ),
            rx.grid(
                _monitor_metric_editor(
                    title="Metas com mais de 50%",
                    value=MetaOverviewCmsState.preview_more50,
                    value_key="more50",
                    label=MetaOverviewCmsState.monitor_more50_label,
                    label_key="more50",
                    icons=MetaOverviewCmsState.monitor_more50_icons,
                    target="more50",
                    placeholder="Ex.: 125",
                ),
                _monitor_metric_editor(
                    title="Em progresso / atingidas",
                    value=MetaOverviewCmsState.preview_progress,
                    value_key="progress",
                    label=MetaOverviewCmsState.monitor_progress_label,
                    label_key="progress",
                    icons=MetaOverviewCmsState.monitor_progress_icons,
                    target="progress",
                    placeholder="Ex.: 89%",
                ),
                _monitor_metric_editor(
                    title="Ações estratégicas concluídas",
                    value=MetaOverviewCmsState.preview_actions,
                    value_key="actions",
                    label=MetaOverviewCmsState.monitor_actions_label,
                    label_key="actions",
                    icons=MetaOverviewCmsState.monitor_actions_icons,
                    target="actions",
                    placeholder="Ex.: 134",
                ),
                _monitor_metric_editor(
                    title="Metas atingidas",
                    value=MetaOverviewCmsState.preview_reached,
                    value_key="reached",
                    label=MetaOverviewCmsState.monitor_reached_label,
                    label_key="reached",
                    icons=MetaOverviewCmsState.monitor_reached_icons,
                    target="reached",
                    placeholder="Ex.: 27",
                ),
                _monitor_metric_editor(
                    title="Execução total",
                    value=MetaOverviewCmsState.preview_execution,
                    value_key="execution",
                    label=MetaOverviewCmsState.monitor_execution_label,
                    label_key="execution",
                    icons=MetaOverviewCmsState.monitor_execution_icons,
                    target="execution",
                    placeholder="Ex.: 48%",
                ),
                rx.box(
                    rx.vstack(
                        rx.text(
                            "Total de ações estratégicas",
                            color=TEXT_PRIMARY,
                            font_weight="700",
                            font_size="0.78rem",
                        ),
                        rx.input(
                            value=(
                                MetaOverviewCmsState
                                .preview_actions_total
                            ),
                            on_change=lambda value: (
                                MetaOverviewCmsState.set_metric_value(
                                    "actions_total",
                                    value,
                                )
                            ),
                            placeholder="Ex.: 353",
                        ),
                        rx.text(
                            "Aparece como TOTAL abaixo de ações concluídas.",
                            color=TEXT_SECONDARY,
                            font_size="0.65rem",
                        ),
                        spacing="2",
                        align="stretch",
                    ),
                    border=f"1px solid {BORDER}",
                    border_radius="10px",
                    padding="0.85rem",
                    width="100%",
                ),
                columns={
                    "initial": "1",
                    "xl": "2",
                },
                spacing="3",
                width="100%",
            ),
            _figma_shell(
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.text(
                                MetaOverviewCmsState.monitor_title,
                                color="#61C2D5",
                                font_weight="700",
                                font_size="1.15rem",
                            ),
                            rx.spacer(),
                            rx.vstack(
                                rx.text(
                                    "Atualização",
                                    color="#777",
                                    font_size="0.55rem",
                                ),
                                rx.text(
                                    MetaOverviewCmsState.updated_label,
                                    color="#555",
                                    font_size="0.65rem",
                                    font_weight="700",
                                ),
                                spacing="0",
                                align="end",
                            ),
                            _icon_strip(
                                MetaOverviewCmsState.monitor_header_icons,
                                "sliders_horizontal",
                            ),
                            width="100%",
                            align="center",
                        ),
                        rx.grid(
                            rx.vstack(
                                _monitor_stat(
                                    MetaOverviewCmsState.preview_more50,
                                    MetaOverviewCmsState.monitor_more50_label,
                                    MetaOverviewCmsState.monitor_more50_icons,
                                ),
                                _monitor_stat(
                                    MetaOverviewCmsState.preview_progress,
                                    MetaOverviewCmsState.monitor_progress_label,
                                    MetaOverviewCmsState.monitor_progress_icons,
                                ),
                                _monitor_stat(
                                    MetaOverviewCmsState.preview_actions,
                                    MetaOverviewCmsState.monitor_actions_label,
                                    MetaOverviewCmsState.monitor_actions_icons,
                                ),
                                rx.text(
                                    MetaOverviewCmsState
                                    .monitor_actions_total_label,
                                    ": ",
                                    MetaOverviewCmsState
                                    .preview_actions_total,
                                    color="#768089",
                                    font_size="0.68rem",
                                ),
                                spacing="0",
                                align="stretch",
                            ),
                            rx.vstack(
                                rx.hstack(
                                    rx.text(
                                        MetaOverviewCmsState.preview_reached,
                                        color="#29245F",
                                        font_size="4rem",
                                        font_weight="700",
                                    ),
                                    _icon_strip(
                                        MetaOverviewCmsState.monitor_reached_icons,
                                        "calendar_check_2",
                                    ),
                                    rx.text(
                                        MetaOverviewCmsState.monitor_reached_label,
                                        color="#29245F",
                                        font_size="0.75rem",
                                        font_weight="600",
                                    ),
                                    spacing="2",
                                    align="center",
                                ),
                                rx.center(
                                    rx.vstack(
                                        rx.text(
                                            MetaOverviewCmsState.preview_execution,
                                            color="#29245F",
                                            font_size="3rem",
                                            font_weight="700",
                                        ),
                                        _icon_strip(
                                            MetaOverviewCmsState.monitor_execution_icons,
                                            "gauge",
                                        ),
                                        rx.text(
                                            MetaOverviewCmsState
                                            .monitor_execution_label,
                                            color="#29245F",
                                            font_size="0.72rem",
                                        ),
                                        spacing="1",
                                        align="center",
                                    ),
                                    width="100%",
                                    flex="1",
                                    border_top="1px solid #D6E0E5",
                                    padding_top="0.75rem",
                                ),
                                spacing="3",
                                align="stretch",
                            ),
                            columns={
                                "initial": "1",
                                "md": "2",
                            },
                            spacing="4",
                            width="100%",
                        ),
                        spacing="4",
                        align="stretch",
                    ),
                    background="white",
                    border="1px solid #D7E0E4",
                    border_radius="15px",
                    padding="1rem",
                    width="100%",
                    min_height="315px",
                ),
            ),
            spacing="4",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="14px",
        padding="1.2rem",
        width="100%",
    )


def _advanced_panel() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.button(
                rx.icon(
                    tag="settings",
                    size=14,
                ),
                rx.cond(
                    MetaOverviewCmsState.advanced_open,
                    "Ocultar configurações avançadas",
                    "Mostrar configurações avançadas",
                ),
                variant="outline",
                on_click=MetaOverviewCmsState.toggle_advanced,
                align_self="start",
            ),
            rx.cond(
                MetaOverviewCmsState.advanced_open,
                rx.vstack(
                    rx.callout(
                        "Aqui ficam a fonte orçamentária e a lista "
                        "genérica de indicadores. Na rotina normal, "
                        "a edição pode ser feita pelos três blocos visuais acima.",
                        icon="settings",
                        color_scheme="gray",
                        width="100%",
                    ),
                    _budget_card(),
                    _know_metas_card(),
                    spacing="4",
                    align="stretch",
                    width="100%",
                ),
                rx.box(),
            ),
            spacing="3",
            align="stretch",
        ),
        width="100%",
    )


def _media_asset_card(
    item,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.image(
                src=item["url"],
                alt=item["alt_text"],
                width="100%",
                height="80px",
                object_fit="contain",
                background=rx.color_mode_cond(
                    "#F7F9FC",
                    "#101827",
                ),
                border_radius="7px",
            ),
            rx.text(
                item["name"],
                font_weight="700",
                color=TEXT_PRIMARY,
                font_size="0.72rem",
            ),
            rx.text(
                item["folder"],
                color=TEXT_SECONDARY,
                font_size="0.6rem",
            ),
            rx.button(
                "Selecionar",
                size="1",
                width="100%",
                on_click=(
                    MetaOverviewCmsState
                    .select_media_icon(
                        item["id"]
                    )
                ),
            ),
            spacing="2",
            align="stretch",
        ),
        border=f"1px solid {BORDER}",
        border_radius="9px",
        padding="0.6rem",
    )


def _media_picker_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(
                "Adicionar ícone"
            ),
            rx.vstack(
                rx.text(
                    "Escolha uma imagem já cadastrada ou envie "
                    "um novo ícone. É possível adicionar vários.",
                    color=TEXT_SECONDARY,
                    font_size="0.74rem",
                ),
                rx.input(
                    placeholder="Buscar na biblioteca...",
                    value=(
                        MetaOverviewCmsState
                        .media_search
                    ),
                    on_change=(
                        MetaOverviewCmsState
                        .set_media_search
                    ),
                    width="100%",
                ),
                rx.grid(
                    rx.foreach(
                        MetaOverviewCmsState
                        .media_assets,
                        _media_asset_card,
                    ),
                    columns={
                        "initial": "2",
                        "md": "4",
                    },
                    spacing="2",
                    width="100%",
                    max_height="300px",
                    overflow_y="auto",
                ),
                rx.divider(),
                rx.heading(
                    "Enviar novo ícone",
                    size="3",
                ),
                rx.grid(
                    rx.input(
                        placeholder="Nome/chave do ícone",
                        value=(
                            MetaOverviewCmsState
                            .icon_upload_name
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_icon_upload_name
                        ),
                    ),
                    rx.input(
                        placeholder="Texto alternativo",
                        value=(
                            MetaOverviewCmsState
                            .icon_upload_alt_text
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_icon_upload_alt_text
                        ),
                    ),
                    columns={
                        "initial": "1",
                        "md": "2",
                    },
                    spacing="2",
                    width="100%",
                ),
                rx.upload(
                    rx.center(
                        rx.vstack(
                            rx.icon(
                                tag="cloud_upload",
                                size=24,
                                color="#1281AA",
                            ),
                            rx.text(
                                "Clique ou arraste o ícone",
                                font_size="0.72rem",
                            ),
                            spacing="1",
                            align="center",
                        ),
                        width="100%",
                    ),
                    id="overview_icon_upload",
                    multiple=False,
                    width="100%",
                    padding="1rem",
                    border=f"1px dashed {BORDER}",
                    border_radius="9px",
                ),
                rx.hstack(
                    rx.button(
                        "Fechar",
                        variant="soft",
                        on_click=(
                            MetaOverviewCmsState
                            .close_media_picker
                        ),
                    ),
                    rx.spacer(),
                    rx.button(
                        rx.cond(
                            MetaOverviewCmsState
                            .icon_uploading,
                            "Enviando...",
                            "Enviar e adicionar",
                        ),
                        loading=(
                            MetaOverviewCmsState
                            .icon_uploading
                        ),
                        disabled=(
                            MetaOverviewCmsState
                            .icon_uploading
                        ),
                        on_click=(
                            MetaOverviewCmsState
                            .upload_icon(
                                rx.upload_files(
                                    upload_id=(
                                        "overview_icon_upload"
                                    )
                                )
                            )
                        ),
                        background="#272361",
                        color="white",
                    ),
                    width="100%",
                    align="center",
                ),
                spacing="3",
                align="stretch",
            ),
            max_width="860px",
        ),
        open=(
            MetaOverviewCmsState
            .media_picker_open
        ),
    )


def _budget_axis_row(
    item,
    index,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(
                    "Eixo ",
                    index + 1,
                    color=TEXT_PRIMARY,
                    font_weight="700",
                    font_size="0.8rem",
                ),
                rx.spacer(),
                rx.cond(
                    MetaOverviewCmsState
                    .budget_source
                    == "cms",
                    rx.button(
                        rx.icon(
                            tag="trash_2",
                            size=13,
                        ),
                        "Remover",
                        size="1",
                        variant="soft",
                        color_scheme="red",
                        on_click=lambda: (
                            MetaOverviewCmsState
                            .remove_axis(
                                index
                            )
                        ),
                    ),
                    rx.box(),
                ),
                width="100%",
                align="center",
            ),

            rx.grid(
                rx.vstack(
                    _field_label(
                        "Nome"
                    ),
                    rx.input(
                        value=item["name"],
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .update_axis_field(
                                index,
                                "name",
                                value,
                            )
                        ),
                        disabled=(
                            MetaOverviewCmsState
                            .budget_source
                            != "cms"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                rx.vstack(
                    _field_label(
                        "Cor"
                    ),
                    rx.input(
                        value=item["color"],
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .update_axis_field(
                                index,
                                "color",
                                value,
                            )
                        ),
                        disabled=(
                            MetaOverviewCmsState
                            .budget_source
                            != "cms"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                rx.vstack(
                    _field_label(
                        "Quantidade de metas"
                    ),
                    rx.input(
                        value=item[
                            "meta_count"
                        ],
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .update_axis_field(
                                index,
                                "meta_count",
                                value,
                            )
                        ),
                        disabled=(
                            MetaOverviewCmsState
                            .budget_source
                            != "cms"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                rx.vstack(
                    _field_label(
                        "Orçamento"
                    ),
                    rx.input(
                        value=item["budget"],
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .update_axis_field(
                                index,
                                "budget",
                                value,
                            )
                        ),
                        disabled=(
                            MetaOverviewCmsState
                            .budget_source
                            != "cms"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                columns={
                    "initial": "1",
                    "md": "2",
                    "xl": "4",
                },
                spacing="3",
                width="100%",
            ),

            spacing="3",
            width="100%",
            align="stretch",
        ),
        padding="0.9rem",
        border=f"1px solid {BORDER}",
        border_radius="9px",
        width="100%",
    )


def _know_item(
    item,
    index,
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(
                    "Card ",
                    index + 1,
                    color=TEXT_PRIMARY,
                    font_weight="700",
                    font_size="0.8rem",
                ),
                rx.spacer(),
                rx.button(
                    rx.icon(
                        tag="trash_2",
                        size=13,
                    ),
                    "Remover",
                    size="1",
                    variant="soft",
                    color_scheme="red",
                    on_click=lambda: (
                        MetaOverviewCmsState
                        .remove_know_item(
                            index
                        )
                    ),
                ),
                width="100%",
                align="center",
            ),

            rx.grid(
                rx.vstack(
                    _field_label(
                        "Nome"
                    ),
                    rx.input(
                        value=item["name"],
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .update_know_item(
                                index,
                                "name",
                                value,
                            )
                        ),
                        placeholder=(
                            "Ex.: Metas atingidas"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                rx.vstack(
                    _field_label(
                        "Valor"
                    ),
                    rx.input(
                        value=item["value"],
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .update_know_item(
                                index,
                                "value",
                                value,
                            )
                        ),
                        placeholder=(
                            "Ex.: 19 ou 93%"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                rx.vstack(
                    _field_label(
                        "Ordem"
                    ),
                    rx.input(
                        value=item["order"],
                        on_change=lambda value: (
                            MetaOverviewCmsState
                            .update_know_item(
                                index,
                                "order",
                                value,
                            )
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                columns={
                    "initial": "1",
                    "md": "3",
                },
                spacing="3",
                width="100%",
            ),

            spacing="3",
            width="100%",
            align="stretch",
        ),
        padding="0.9rem",
        border=f"1px solid {BORDER}",
        border_radius="9px",
        width="100%",
    )


def _budget_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.vstack(
                    rx.heading(
                        "Orçamento Geral",
                        size="5",
                        color=TEXT_PRIMARY,
                        font_family=(
                            FONT_FAMILY_SECUNDARY
                        ),
                    ),
                    rx.text(
                        (
                            "Consolidado automaticamente a partir "
                            "do orçamento das Metas sincronizadas."
                        ),
                        color=TEXT_SECONDARY,
                        font_size="0.74rem",
                    ),
                    spacing="1",
                    align="start",
                ),
                rx.spacer(),
                rx.badge(
                    MetaOverviewCmsState
                    .source_label,
                    variant="soft",
                    color_scheme=rx.cond(
                        MetaOverviewCmsState
                        .budget_source
                        == "smae",
                        "blue",
                        rx.cond(
                            MetaOverviewCmsState
                            .budget_source
                            == "legacy",
                            "gray",
                            "orange",
                        ),
                    ),
                ),
                width="100%",
                align="center",
            ),

            rx.cond(
                MetaOverviewCmsState
                .budget_update_available,
                rx.callout(
                    (
                        "O SMAE possui novos valores orçamentários. "
                        "O orçamento personalizado foi preservado."
                    ),
                    icon="refresh_cw",
                    color_scheme="orange",
                    width="100%",
                ),
                rx.box(),
            ),

            rx.hstack(
                rx.cond(
                    MetaOverviewCmsState
                    .budget_source
                    != "cms",
                    rx.button(
                        "Personalizar orçamento",
                        size="2",
                        variant="soft",
                        on_click=(
                            MetaOverviewCmsState
                            .enable_budget_override
                        ),
                    ),
                    rx.button(
                        rx.icon(
                            tag="refresh_ccw",
                            size=13,
                        ),
                        "Voltar ao automático",
                        size="2",
                        variant="soft",
                        on_click=(
                            MetaOverviewCmsState
                            .use_automatic_budget
                        ),
                    ),
                ),
                rx.spacer(),
                rx.cond(
                    MetaOverviewCmsState
                    .budget_source
                    == "cms",
                    rx.button(
                        rx.icon(
                            tag="plus",
                            size=13,
                        ),
                        "Adicionar eixo",
                        size="2",
                        variant="soft",
                        on_click=(
                            MetaOverviewCmsState
                            .add_axis
                        ),
                    ),
                    rx.box(),
                ),
                width="100%",
                align="center",
                wrap="wrap",
            ),

            rx.grid(
                rx.vstack(
                    _field_label(
                        "Orçamento total"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .total_budget
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_total_budget
                        ),
                        disabled=(
                            MetaOverviewCmsState
                            .budget_source
                            != "cms"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                rx.vstack(
                    _field_label(
                        "Total de metas"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .total_metas
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_total_metas
                        ),
                        disabled=(
                            MetaOverviewCmsState
                            .budget_source
                            != "cms"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                columns={
                    "initial": "1",
                    "md": "2",
                },
                spacing="3",
                width="100%",
            ),

            rx.vstack(
                rx.foreach(
                    MetaOverviewCmsState
                    .axes_budget,
                    _budget_axis_row,
                ),
                spacing="3",
                width="100%",
                align="stretch",
            ),

            spacing="4",
            width="100%",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="12px",
        padding="1.2rem",
        width="100%",
    )


def _know_metas_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.vstack(
                    rx.heading(
                        "Conheça Metas",
                        size="5",
                        color=TEXT_PRIMARY,
                        font_family=(
                            FONT_FAMILY_SECUNDARY
                        ),
                    ),
                    rx.text(
                        (
                            "Cards editoriais totalmente manuais. "
                            "Nome, valor e ordem ficam sob controle do CMS."
                        ),
                        color=TEXT_SECONDARY,
                        font_size="0.74rem",
                    ),
                    spacing="1",
                    align="start",
                ),
                rx.spacer(),
                rx.button(
                    rx.icon(
                        tag="plus",
                        size=13,
                    ),
                    "Adicionar card",
                    size="2",
                    variant="soft",
                    on_click=(
                        MetaOverviewCmsState
                        .add_know_item
                    ),
                ),
                width="100%",
                align="center",
            ),

            rx.vstack(
                _field_label(
                    "Título da seção"
                ),
                rx.input(
                    value=(
                        MetaOverviewCmsState
                        .know_title
                    ),
                    on_change=(
                        MetaOverviewCmsState
                        .set_know_title
                    ),
                    width="100%",
                ),
                spacing="1",
                width="100%",
            ),

            rx.vstack(
                rx.foreach(
                    MetaOverviewCmsState
                    .know_items,
                    _know_item,
                ),
                spacing="3",
                width="100%",
                align="stretch",
            ),

            spacing="4",
            width="100%",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="12px",
        padding="1.2rem",
        width="100%",
    )


def _action_bar() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.cond(
                MetaOverviewCmsState
                .error_message
                != "",
                rx.callout(
                    MetaOverviewCmsState
                    .error_message,
                    icon="triangle_alert",
                    color_scheme="red",
                    width="100%",
                ),
                rx.box(),
            ),

            rx.cond(
                MetaOverviewCmsState
                .success_message
                != "",
                rx.callout(
                    MetaOverviewCmsState
                    .success_message,
                    icon="circle_check",
                    color_scheme="green",
                    width="100%",
                ),
                rx.box(),
            ),

            rx.grid(
                rx.vstack(
                    _field_label(
                        "Nota da publicação"
                    ),
                    rx.input(
                        value=(
                            MetaOverviewCmsState
                            .publication_note
                        ),
                        on_change=(
                            MetaOverviewCmsState
                            .set_publication_note
                        ),
                        placeholder=(
                            "Ex.: atualização dos indicadores"
                        ),
                        width="100%",
                    ),
                    spacing="1",
                    width="100%",
                ),

                rx.hstack(
                    rx.button(
                        rx.icon(
                            tag="save",
                            size=14,
                        ),
                        "Salvar rascunho",
                        variant="outline",
                        on_click=(
                            MetaOverviewCmsState
                            .save_draft
                        ),
                        disabled=(
                            ~MetaOverviewCmsState
                            .can_edit_content
                        ),
                    ),

                    rx.cond(
                        MetaOverviewCmsState
                        .can_publish_content,
                        rx.button(
                            rx.icon(
                                tag="send",
                                size=14,
                            ),
                            "Publicar",
                            background="#272361",
                            color="white",
                            on_click=(
                                MetaOverviewCmsState
                                .publish
                            ),
                        ),
                        rx.box(),
                    ),

                    spacing="2",
                    justify="end",
                    wrap="wrap",
                ),

                columns={
                    "initial": "1",
                    "lg": "2",
                },
                spacing="4",
                align_items="end",
                width="100%",
            ),

            spacing="3",
            width="100%",
            align="stretch",
        ),
        background=SURFACE,
        border=f"1px solid {BORDER}",
        border_radius="12px",
        padding="1rem",
        width="100%",
    )


def overview_content() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.vstack(
                rx.text(
                    "SITE / METAS",
                    color="#1281AA",
                    font_size="0.72rem",
                    font_weight="700",
                    letter_spacing="0.08em",
                ),
                rx.heading(
                    "Visão Geral",
                    size="7",
                    color=TEXT_PRIMARY,
                    font_family=(
                        FONT_FAMILY_SECUNDARY
                    ),
                ),
                rx.text(
                    (
                        "Editor visual do painel público. Altere textos, cores, "
                        "ordem dos eixos e ícones vendo o resultado na própria tela."
                    ),
                    color=TEXT_SECONDARY,
                    font_family=(
                        FONT_FAMILY_PRIMARY
                    ),
                    font_size="0.84rem",
                ),
                spacing="2",
                align="start",
            ),
            rx.spacer(),
            rx.badge(
                MetaOverviewCmsState
                .status_label,
                color_scheme=rx.cond(
                    MetaOverviewCmsState
                    .status_label
                    == "Publicado",
                    "green",
                    "orange",
                ),
                variant="soft",
            ),
            width="100%",
            align="start",
        ),

        rx.hstack(
            rx.link(
                rx.button(
                    rx.icon(
                        tag="arrow_left",
                        size=14,
                    ),
                    "Metas",
                    variant="outline",
                ),
                href="/admin/site/metas",
                text_decoration="none",
            ),
            width="100%",
        ),

        rx.cond(
            MetaOverviewCmsState.loading,
            rx.center(
                rx.spinner(
                    size="3"
                ),
                min_height="300px",
                width="100%",
            ),
            rx.vstack(
                _block_total_metas(),
                _block_eixos(),
                _block_monitoramento(),
                _advanced_panel(),
                _action_bar(),
                _media_picker_dialog(),
                spacing="4",
                width="100%",
                align="stretch",
            ),
        ),

        spacing="5",
        width="100%",
        max_width="1180px",
        margin="0 auto",
        padding_bottom="5rem",
        align="stretch",
    )


def meta_overview_cms_page() -> rx.Component:
    return admin_layout(
        overview_content()
    )
