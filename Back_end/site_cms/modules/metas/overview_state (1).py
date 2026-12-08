from __future__ import annotations

from copy import deepcopy
from typing import Any

import reflex as rx

from Back_end.access.core.guards import (
    can_access,
)
from Back_end.access.core.permissions import (
    Permission,
)
from Back_end.access.states.auth_state import (
    AuthState,
)
from Back_end.site_cms.modules.metas.overview_service import (
    get_effective_budget,
    get_overview_section,
)
from Back_end.site_cms.modules.metas.overview_seed import (
    default_overview_presentation,
)
from Back_end.media_library.service import (
    get_asset,
    list_assets,
    public_asset_url,
    save_asset,
)
from Back_end.site_cms.services.editorial_service import (
    publish_section,
    save_section_draft,
)


KnowMetaRow = dict[str, str]
AxisBudgetRow = dict[str, str]
IconRow = dict[str, str]
MediaRow = dict[str, str]


def _format_money_input(
    value: Any,
) -> str:
    try:
        number = float(
            value or 0
        )
    except (
        TypeError,
        ValueError,
    ):
        return "0"

    if number.is_integer():
        return str(
            int(number)
        )

    return str(number)


def _parse_number(
    value: object,
) -> float:
    raw = str(
        value or ""
    ).strip()

    if not raw:
        return 0.0

    normalized = (
        raw
        .replace("R$", "")
        .replace(" ", "")
    )

    if (
        "," in normalized
        and "." in normalized
    ):
        normalized = (
            normalized
            .replace(".", "")
            .replace(",", ".")
        )
    elif "," in normalized:
        normalized = (
            normalized
            .replace(",", ".")
        )

    try:
        return float(
            normalized
        )
    except ValueError:
        return 0.0


def _parse_int(
    value: object,
) -> int:
    try:
        return int(
            float(
                str(
                    value or "0"
                )
                .strip()
                .replace(",", ".")
            )
        )
    except ValueError:
        return 0


class MetaOverviewCmsState(AuthState):
    """CMS da Visão Geral das Metas."""

    section_id: int | None = None

    loading: bool = False
    saving: bool = False
    publishing: bool = False

    error_message: str = ""
    success_message: str = ""

    status_label: str = ""

    # ========================================================
    # ORÇAMENTO
    # ========================================================

    budget_source: str = "smae"
    budget_update_available: bool = False

    total_budget: str = "0"
    total_metas: str = "0"

    axes_budget: list[
        AxisBudgetRow
    ] = []

    # ========================================================
    # CONHEÇA METAS
    # ========================================================

    know_title: str = "CONHEÇA METAS"

    know_items: list[
        KnowMetaRow
    ] = []

    publication_note: str = ""

    # ========================================================
    # APRESENTAÇÃO / PREVIEW DO PAINEL
    # ========================================================

    updated_label: str = "SET.2026"

    total_card_title: str = "TOTAL DE METAS"
    total_card_subtitle: str = "divididas em 4 eixos"

    axis_universo_description: str = (
        "São Paulo em sua dimensão física, natural e territorial."
    )
    axis_viver_description: str = (
        "Proteção social, saúde, educação, cultura e segurança."
    )
    axis_cidade_description: str = (
        "Emprego, qualificação, negócios e economia criativa."
    )
    axis_capital_description: str = (
        "Inovação, transparência e serviços públicos acessíveis."
    )

    axis_order: list[str] = [
        "universo",
        "viver",
        "cidade",
        "capital",
    ]

    axis_universo_color: str = "#3DB54A"
    axis_viver_color: str = "#F16622"
    axis_cidade_color: str = "#0000AB"
    axis_capital_color: str = "#792D49"

    commitment_label: str = (
        "recursos empenhados até setembro de 2026"
    )

    monitor_title: str = "PAINEL DE MONITORAMENTO"
    monitor_more50_label: str = (
        "Metas com mais de 50% de execução"
    )
    monitor_progress_label: str = (
        "Metas em progresso e/ou atingidas"
    )
    monitor_actions_label: str = (
        "Ações estratégicas concluídas"
    )
    monitor_actions_total_label: str = "TOTAL"
    monitor_reached_label: str = "METAS ATINGIDAS"
    monitor_execution_label: str = "Execução total"

    total_icons: list[IconRow] = []
    axis_universo_icons: list[IconRow] = []
    axis_viver_icons: list[IconRow] = []
    axis_cidade_icons: list[IconRow] = []
    axis_capital_icons: list[IconRow] = []
    commitment_icons: list[IconRow] = []
    monitor_header_icons: list[IconRow] = []
    monitor_more50_icons: list[IconRow] = []
    monitor_progress_icons: list[IconRow] = []
    monitor_actions_icons: list[IconRow] = []
    monitor_reached_icons: list[IconRow] = []
    monitor_execution_icons: list[IconRow] = []

    media_picker_open: bool = False
    media_picker_target: str = ""
    media_search: str = ""
    media_assets: list[MediaRow] = []

    icon_upload_name: str = ""
    icon_upload_alt_text: str = ""
    icon_uploading: bool = False

    advanced_open: bool = False

    # ========================================================
    # PERMISSÕES
    # ========================================================

    @rx.var
    def can_edit_content(
        self,
    ) -> bool:
        return can_access(
            self.current_user_role,
            Permission.SITE_EDIT,
        )

    @rx.var
    def can_publish_content(
        self,
    ) -> bool:
        return can_access(
            self.current_user_role,
            Permission.SITE_PUBLISH,
        )

    @rx.var
    def source_label(
        self,
    ) -> str:
        if (
            self.budget_source
            == "cms"
        ):
            return "Personalizado"

        if (
            self.budget_source
            == "legacy"
        ):
            return "API antiga"

        return "SMAE"

    def _actor_user_id(
        self,
    ) -> int | None:
        value = self.current_user_id

        if value is None:
            return None

        try:
            return int(
                str(value).strip()
            )
        except (
            TypeError,
            ValueError,
        ):
            return None

    @staticmethod
    def _serialize_media(
        asset,
    ) -> MediaRow:
        return {
            "id": str(
                int(asset.id or 0)
            ),
            "name": str(
                asset.name or ""
            ),
            "folder": str(
                asset.folder or ""
            ),
            "original_name": str(
                asset.original_name or ""
            ),
            "alt_text": str(
                asset.alt_text or ""
            ),
            "url": str(
                public_asset_url(
                    int(asset.id or 0)
                )
            ),
        }

    @staticmethod
    def _resolve_icon_rows(
        specs: list[dict[str, Any]] | None,
    ) -> list[IconRow]:
        result: list[IconRow] = []

        ordered = sorted(
            list(specs or []),
            key=lambda item: int(
                item.get("order")
                or 0
            ),
        )

        for spec in ordered:
            media_id = _parse_int(
                spec.get(
                    "media_id"
                )
            )

            if media_id <= 0:
                continue

            asset = get_asset(
                media_id
            )

            if asset is None:
                continue

            result.append({
                "media_id": str(
                    media_id
                ),
                "name": str(
                    asset.name or ""
                ),
                "alt_text": str(
                    asset.alt_text or ""
                ),
                "url": str(
                    public_asset_url(
                        media_id
                    )
                ),
            })

        return result

    def _load_presentation(
        self,
        content: dict[str, Any],
    ) -> None:
        defaults = (
            default_overview_presentation()
        )
        presentation = deepcopy(
            defaults
        )

        custom = (
            content.get(
                "presentation"
            )
            or {}
        )

        presentation[
            "updated_label"
        ] = str(
            custom.get(
                "updated_label"
            )
            or presentation[
                "updated_label"
            ]
        )

        for block_key in (
            "total_card",
            "commitment",
        ):
            block = dict(
                presentation.get(
                    block_key
                )
                or {}
            )
            block.update(
                custom.get(
                    block_key
                )
                or {}
            )
            presentation[
                block_key
            ] = block

        monitor = dict(
            presentation.get(
                "monitor"
            )
            or {}
        )
        custom_monitor = (
            custom.get(
                "monitor"
            )
            or {}
        )

        monitor[
            "title"
        ] = str(
            custom_monitor.get(
                "title"
            )
            or monitor.get(
                "title"
            )
            or ""
        )
        monitor[
            "icons"
        ] = list(
            custom_monitor.get(
                "icons"
            )
            or monitor.get(
                "icons"
            )
            or []
        )

        for block_key in (
            "more50",
            "progress",
            "actions",
            "reached",
            "execution",
        ):
            block = dict(
                monitor.get(
                    block_key
                )
                or {}
            )
            block.update(
                custom_monitor.get(
                    block_key
                )
                or {}
            )
            monitor[
                block_key
            ] = block

        presentation[
            "monitor"
        ] = monitor

        default_axes = {
            str(
                item.get(
                    "key"
                )
                or ""
            ): deepcopy(item)
            for item in (
                presentation.get(
                    "axes"
                )
                or []
            )
        }

        for item in (
            custom.get(
                "axes"
            )
            or []
        ):
            key = str(
                item.get(
                    "key"
                )
                or ""
            ).strip()

            if (
                key
                and key in default_axes
            ):
                default_axes[
                    key
                ].update(
                    item
                )

        axes = default_axes

        custom_axes = list(
            custom.get(
                "axes"
            )
            or []
        )

        ordered_keys: list[str] = []

        for position, item in enumerate(
            sorted(
                custom_axes,
                key=lambda axis: int(
                    axis.get(
                        "order"
                    )
                    or 999
                ),
            )
            if custom_axes
            else [],
        ):
            key = str(
                item.get(
                    "key"
                )
                or ""
            ).strip()

            if (
                key in axes
                and key not in ordered_keys
            ):
                ordered_keys.append(
                    key
                )

        for key in (
            "universo",
            "viver",
            "cidade",
            "capital",
        ):
            if key not in ordered_keys:
                ordered_keys.append(
                    key
                )

        self.axis_order = ordered_keys

        self.updated_label = str(
            presentation.get(
                "updated_label"
            )
            or "SET.2026"
        )

        total = (
            presentation.get(
                "total_card"
            )
            or {}
        )
        self.total_card_title = str(
            total.get(
                "title"
            )
            or "TOTAL DE METAS"
        )
        self.total_card_subtitle = str(
            total.get(
                "subtitle"
            )
            or ""
        )
        self.total_icons = (
            self._resolve_icon_rows(
                total.get(
                    "icons"
                )
            )
        )

        self.axis_universo_description = str(
            axes.get(
                "universo",
                {},
            ).get(
                "description"
            )
            or ""
        )
        self.axis_viver_description = str(
            axes.get(
                "viver",
                {},
            ).get(
                "description"
            )
            or ""
        )
        self.axis_cidade_description = str(
            axes.get(
                "cidade",
                {},
            ).get(
                "description"
            )
            or ""
        )
        self.axis_capital_description = str(
            axes.get(
                "capital",
                {},
            ).get(
                "description"
            )
            or ""
        )

        budget_colors = {
            str(row.get("name") or "").casefold(): str(
                row.get("color") or ""
            )
            for row in self.axes_budget
        }

        self.axis_universo_color = str(
            axes.get("universo", {}).get("color")
            or budget_colors.get("universo sp")
            or "#3DB54A"
        )
        self.axis_viver_color = str(
            axes.get("viver", {}).get("color")
            or budget_colors.get("viver são paulo")
            or "#F16622"
        )
        self.axis_cidade_color = str(
            axes.get("cidade", {}).get("color")
            or budget_colors.get("cidade empreendedora")
            or "#0000AB"
        )
        self.axis_capital_color = str(
            axes.get("capital", {}).get("color")
            or budget_colors.get("capital do futuro")
            or "#792D49"
        )

        self.axis_universo_icons = (
            self._resolve_icon_rows(
                axes.get(
                    "universo",
                    {},
                ).get(
                    "icons"
                )
            )
        )
        self.axis_viver_icons = (
            self._resolve_icon_rows(
                axes.get(
                    "viver",
                    {},
                ).get(
                    "icons"
                )
            )
        )
        self.axis_cidade_icons = (
            self._resolve_icon_rows(
                axes.get(
                    "cidade",
                    {},
                ).get(
                    "icons"
                )
            )
        )
        self.axis_capital_icons = (
            self._resolve_icon_rows(
                axes.get(
                    "capital",
                    {},
                ).get(
                    "icons"
                )
            )
        )

        commitment = (
            presentation.get(
                "commitment"
            )
            or {}
        )
        self.commitment_label = str(
            commitment.get(
                "label"
            )
            or ""
        )
        self.commitment_icons = (
            self._resolve_icon_rows(
                commitment.get(
                    "icons"
                )
            )
        )

        self.monitor_title = str(
            monitor.get(
                "title"
            )
            or ""
        )
        self.monitor_header_icons = (
            self._resolve_icon_rows(
                monitor.get(
                    "icons"
                )
            )
        )

        more50 = (
            monitor.get(
                "more50"
            )
            or {}
        )
        progress = (
            monitor.get(
                "progress"
            )
            or {}
        )
        actions = (
            monitor.get(
                "actions"
            )
            or {}
        )
        reached = (
            monitor.get(
                "reached"
            )
            or {}
        )
        execution = (
            monitor.get(
                "execution"
            )
            or {}
        )

        self.monitor_more50_label = str(
            more50.get(
                "label"
            )
            or ""
        )
        self.monitor_progress_label = str(
            progress.get(
                "label"
            )
            or ""
        )
        self.monitor_actions_label = str(
            actions.get(
                "label"
            )
            or ""
        )
        self.monitor_actions_total_label = str(
            actions.get(
                "total_label"
            )
            or "TOTAL"
        )
        self.monitor_reached_label = str(
            reached.get(
                "label"
            )
            or ""
        )
        self.monitor_execution_label = str(
            execution.get(
                "label"
            )
            or ""
        )

        self.monitor_more50_icons = (
            self._resolve_icon_rows(
                more50.get(
                    "icons"
                )
            )
        )
        self.monitor_progress_icons = (
            self._resolve_icon_rows(
                progress.get(
                    "icons"
                )
            )
        )
        self.monitor_actions_icons = (
            self._resolve_icon_rows(
                actions.get(
                    "icons"
                )
            )
        )
        self.monitor_reached_icons = (
            self._resolve_icon_rows(
                reached.get(
                    "icons"
                )
            )
        )
        self.monitor_execution_icons = (
            self._resolve_icon_rows(
                execution.get(
                    "icons"
                )
            )
        )

    @staticmethod
    def _icons_payload(
        rows: list[IconRow],
    ) -> list[dict[str, int]]:
        return [
            {
                "media_id": _parse_int(
                    row.get(
                        "media_id"
                    )
                ),
                "order": index + 1,
            }
            for index, row
            in enumerate(rows)
            if _parse_int(
                row.get(
                    "media_id"
                )
            ) > 0
        ]

    def _current_axes_presentation(
        self,
    ) -> list[dict[str, Any]]:
        data = {
            "universo": {
                "key": "universo",
                "name": "Universo SP",
                "color": self.axis_universo_color.strip(),
                "description": self.axis_universo_description.strip(),
                "icons": self._icons_payload(
                    self.axis_universo_icons
                ),
            },
            "viver": {
                "key": "viver",
                "name": "Viver São Paulo",
                "color": self.axis_viver_color.strip(),
                "description": self.axis_viver_description.strip(),
                "icons": self._icons_payload(
                    self.axis_viver_icons
                ),
            },
            "cidade": {
                "key": "cidade",
                "name": "Cidade Empreendedora",
                "color": self.axis_cidade_color.strip(),
                "description": self.axis_cidade_description.strip(),
                "icons": self._icons_payload(
                    self.axis_cidade_icons
                ),
            },
            "capital": {
                "key": "capital",
                "name": "Capital do Futuro",
                "color": self.axis_capital_color.strip(),
                "description": self.axis_capital_description.strip(),
                "icons": self._icons_payload(
                    self.axis_capital_icons
                ),
            },
        }

        ordered: list[dict[str, Any]] = []

        for index, key in enumerate(
            self.axis_order
        ):
            if key not in data:
                continue

            item = dict(
                data[key]
            )
            item[
                "order"
            ] = index + 1
            ordered.append(
                item
            )

        for key in (
            "universo",
            "viver",
            "cidade",
            "capital",
        ):
            if any(
                item.get("key") == key
                for item in ordered
            ):
                continue

            item = dict(
                data[key]
            )
            item[
                "order"
            ] = len(
                ordered
            ) + 1
            ordered.append(
                item
            )

        return ordered

    def _current_presentation(
        self,
    ) -> dict[str, Any]:
        return {
            "updated_label": (
                self.updated_label
                .strip()
            ),
            "total_card": {
                "title": (
                    self.total_card_title
                    .strip()
                ),
                "subtitle": (
                    self.total_card_subtitle
                    .strip()
                ),
                "icons": (
                    self._icons_payload(
                        self.total_icons
                    )
                ),
            },
            "axes": self._current_axes_presentation(),
            "commitment": {
                "label": (
                    self.commitment_label
                    .strip()
                ),
                "icons": (
                    self._icons_payload(
                        self.commitment_icons
                    )
                ),
            },
            "monitor": {
                "title": (
                    self.monitor_title
                    .strip()
                ),
                "icons": (
                    self._icons_payload(
                        self.monitor_header_icons
                    )
                ),
                "more50": {
                    "label": (
                        self.monitor_more50_label
                        .strip()
                    ),
                    "icons": (
                        self._icons_payload(
                            self.monitor_more50_icons
                        )
                    ),
                },
                "progress": {
                    "label": (
                        self.monitor_progress_label
                        .strip()
                    ),
                    "icons": (
                        self._icons_payload(
                            self.monitor_progress_icons
                        )
                    ),
                },
                "actions": {
                    "label": (
                        self.monitor_actions_label
                        .strip()
                    ),
                    "total_label": (
                        self.monitor_actions_total_label
                        .strip()
                    ),
                    "icons": (
                        self._icons_payload(
                            self.monitor_actions_icons
                        )
                    ),
                },
                "reached": {
                    "label": (
                        self.monitor_reached_label
                        .strip()
                    ),
                    "icons": (
                        self._icons_payload(
                            self.monitor_reached_icons
                        )
                    ),
                },
                "execution": {
                    "label": (
                        self.monitor_execution_label
                        .strip()
                    ),
                    "icons": (
                        self._icons_payload(
                            self.monitor_execution_icons
                        )
                    ),
                },
            },
        }

    def _get_icon_rows(
        self,
        target: str,
    ) -> list[IconRow]:
        mapping = {
            "total": self.total_icons,
            "axis_universo": self.axis_universo_icons,
            "axis_viver": self.axis_viver_icons,
            "axis_cidade": self.axis_cidade_icons,
            "axis_capital": self.axis_capital_icons,
            "commitment": self.commitment_icons,
            "monitor_header": self.monitor_header_icons,
            "more50": self.monitor_more50_icons,
            "progress": self.monitor_progress_icons,
            "actions": self.monitor_actions_icons,
            "reached": self.monitor_reached_icons,
            "execution": self.monitor_execution_icons,
        }
        return [
            dict(row)
            for row in (
                mapping.get(
                    target
                )
                or []
            )
        ]

    def _set_icon_rows(
        self,
        target: str,
        rows: list[IconRow],
    ) -> None:
        clean = [
            dict(row)
            for row in rows
        ]

        if target == "total":
            self.total_icons = clean
        elif target == "axis_universo":
            self.axis_universo_icons = clean
        elif target == "axis_viver":
            self.axis_viver_icons = clean
        elif target == "axis_cidade":
            self.axis_cidade_icons = clean
        elif target == "axis_capital":
            self.axis_capital_icons = clean
        elif target == "commitment":
            self.commitment_icons = clean
        elif target == "monitor_header":
            self.monitor_header_icons = clean
        elif target == "more50":
            self.monitor_more50_icons = clean
        elif target == "progress":
            self.monitor_progress_icons = clean
        elif target == "actions":
            self.monitor_actions_icons = clean
        elif target == "reached":
            self.monitor_reached_icons = clean
        elif target == "execution":
            self.monitor_execution_icons = clean

    def _reload_media_assets(
        self,
    ) -> None:
        self.media_assets = [
            self._serialize_media(
                asset
            )
            for asset in list_assets(
                search=self.media_search,
                media_type="image",
                folder="all",
            )
        ]

    def _metric_value(
        self,
        *needles: str,
    ) -> str:
        normalized_needles = [
            needle.casefold()
            for needle in needles
        ]

        for item in self.know_items:
            name = str(
                item.get(
                    "name"
                )
                or ""
            ).casefold()

            if all(
                needle in name
                for needle in normalized_needles
            ):
                return str(
                    item.get(
                        "value"
                    )
                    or "—"
                )

        return "—"

    @rx.var
    def preview_reached(
        self,
    ) -> str:
        return self._metric_value(
            "atingid"
        )

    @rx.var
    def preview_more50(
        self,
    ) -> str:
        return self._metric_value(
            "50"
        )

    @rx.var
    def preview_progress(
        self,
    ) -> str:
        return self._metric_value(
            "progresso"
        )

    @rx.var
    def preview_execution(
        self,
    ) -> str:
        return self._metric_value(
            "execução",
            "total",
        )

    @rx.var
    def preview_committed(
        self,
    ) -> str:
        return self._metric_value(
            "empenhad"
        )

    @rx.var
    def preview_actions(
        self,
    ) -> str:
        return self._metric_value(
            "ações",
            "conclu"
        )

    @rx.var
    def preview_actions_total(
        self,
    ) -> str:
        return self._metric_value(
            "total",
            "ações"
        )

    @rx.var
    def axis_order_label(
        self,
    ) -> str:
        names = {
            "universo": "Universo SP",
            "viver": "Viver São Paulo",
            "cidade": "Cidade Empreendedora",
            "capital": "Capital do Futuro",
        }

        return "  →  ".join(
            names.get(key, key)
            for key in self.axis_order
        )

    def _require_edit(
        self,
    ) -> bool:
        if not can_access(
            self.current_user_role,
            Permission.SITE_EDIT,
        ):
            self.error_message = (
                "Seu perfil não possui permissão "
                "para editar o Site."
            )
            return False

        return True

    def _require_publish(
        self,
    ) -> bool:
        if not can_access(
            self.current_user_role,
            Permission.SITE_PUBLISH,
        ):
            self.error_message = (
                "Seu perfil não possui permissão "
                "para publicar o Site."
            )
            return False

        return True

    def _load_budget(
        self,
        content: dict[str, Any],
    ) -> None:
        budget_wrapper = (
            content.get("budget")
            or {}
        )

        self.budget_source = str(
            budget_wrapper.get(
                "source"
            )
            or "smae"
        )

        self.budget_update_available = bool(
            budget_wrapper.get(
                "update_available"
            )
        )

        budget = get_effective_budget(
            content
        )

        self.total_budget = (
            _format_money_input(
                budget.get(
                    "total_budget"
                )
            )
        )

        self.total_metas = str(
            budget.get(
                "total_metas"
            )
            or 0
        )

        self.axes_budget = [
            {
                "name": str(
                    item.get(
                        "name"
                    )
                    or ""
                ),
                "color": str(
                    item.get(
                        "color"
                    )
                    or ""
                ),
                "meta_count": str(
                    item.get(
                        "meta_count"
                    )
                    or 0
                ),
                "budget": (
                    _format_money_input(
                        item.get(
                            "budget"
                        )
                    )
                ),
            }
            for item in (
                budget.get(
                    "axes"
                )
                or []
            )
        ]

    def _load_know_metas(
        self,
        content: dict[str, Any],
    ) -> None:
        know = (
            content.get(
                "know_metas"
            )
            or {}
        )

        self.know_title = str(
            know.get(
                "title"
            )
            or "CONHEÇA METAS"
        )

        self.know_items = [
            {
                "name": str(
                    item.get(
                        "name"
                    )
                    or ""
                ),
                "value": str(
                    item.get(
                        "value"
                    )
                    or ""
                ),
                "order": str(
                    item.get(
                        "order"
                    )
                    or index + 1
                ),
            }
            for index, item
            in enumerate(
                know.get(
                    "items"
                )
                or []
            )
        ]

    def _load_section(
        self,
    ) -> bool:
        section = (
            get_overview_section()
        )

        if (
            section is None
            or section.id is None
        ):
            self.error_message = (
                "A Visão Geral ainda não foi inicializada. "
                "Execute bootstrap_overview."
            )
            return False

        self.section_id = int(
            section.id
        )

        content = dict(
            section.draft_content
            or section.published_content
            or {}
        )

        self._load_budget(
            content
        )
        self._load_know_metas(
            content
        )
        self._load_presentation(
            content
        )

        self.status_label = (
            "Rascunho"
            if (
                section.draft_content
                != section.published_content
            )
            else "Publicado"
        )

        return True

    def _current_budget_value(
        self,
    ) -> dict[str, Any]:
        return {
            "total_budget": (
                _parse_number(
                    self.total_budget
                )
            ),
            "total_metas": (
                _parse_int(
                    self.total_metas
                )
            ),
            "axes": [
                {
                    "name": str(
                        row.get(
                            "name"
                        )
                        or ""
                    ).strip(),
                    "color": str(
                        row.get(
                            "color"
                        )
                        or ""
                    ).strip(),
                    "meta_count": (
                        _parse_int(
                            row.get(
                                "meta_count"
                            )
                        )
                    ),
                    "budget": (
                        _parse_number(
                            row.get(
                                "budget"
                            )
                        )
                    ),
                }
                for row in (
                    self.axes_budget
                )
            ],
            "source": (
                self.budget_source
            ),
        }

    def _build_content(
        self,
    ) -> dict[str, Any]:
        section = (
            get_overview_section()
        )

        base = dict(
            section.draft_content
            or {}
        ) if section else {}

        budget_wrapper = deepcopy(
            base.get("budget")
            or {}
        )

        if (
            self.budget_source
            == "cms"
        ):
            budget_wrapper[
                "source"
            ] = "cms"
            budget_wrapper[
                "cms_value"
            ] = (
                self._current_budget_value()
            )
        else:
            # Mantém a origem automática que já está ativa.
            # Pode ser "legacy" enquanto o orçamento SMAE local
            # ainda não estiver disponível.
            budget_wrapper[
                "source"
            ] = self.budget_source
            budget_wrapper[
                "cms_value"
            ] = None
            budget_wrapper[
                "update_available"
            ] = False

        know_items = [
            {
                "name": str(
                    row.get(
                        "name"
                    )
                    or ""
                ).strip(),
                "value": str(
                    row.get(
                        "value"
                    )
                    or ""
                ).strip(),
                "order": str(
                    row.get(
                        "order"
                    )
                    or ""
                ).strip(),
            }
            for row in (
                self.know_items
            )
        ]

        def _know_sort_key(
            item: dict[str, str],
        ):
            raw = str(
                item.get(
                    "order"
                )
                or ""
            ).strip()

            try:
                return (
                    0,
                    int(raw),
                )
            except ValueError:
                return (
                    1,
                    raw.casefold(),
                )

        know_items.sort(
            key=_know_sort_key
        )

        return {
            **base,
            "budget": (
                budget_wrapper
            ),
            "know_metas": {
                "title": (
                    self.know_title
                    .strip()
                ),
                "items": know_items,
            },
            "presentation": (
                self._current_presentation()
            ),
        }

    # ========================================================
    # LOAD
    # ========================================================

    @rx.event
    def load_page(
        self,
    ):
        redirect = (
            self._require_permission(
                Permission.SITE_VIEW
            )
        )

        if redirect is not None:
            return redirect

        self.loading = True
        self.error_message = ""
        self.success_message = ""
        self.publication_note = ""

        yield

        try:
            self._load_section()

        except Exception as error:
            print(
                "Erro ao carregar Visão Geral CMS: "
                f"{error}"
            )

            self.error_message = (
                "Não foi possível carregar "
                "a Visão Geral."
            )

        finally:
            self.loading = False

    # ========================================================
    # ORÇAMENTO
    # ========================================================

    @rx.event
    def enable_budget_override(
        self,
    ):
        self.budget_source = "cms"
        self.budget_update_available = False

    @rx.event
    def use_automatic_budget(
        self,
    ):
        section = (
            get_overview_section()
        )

        if section is None:
            return

        content = dict(
            section.draft_content
            or {}
        )

        budget_wrapper = (
            content.get(
                "budget"
            )
            or {}
        )

        smae_value = (
            budget_wrapper.get(
                "smae_value"
            )
            or {}
        )

        legacy_value = (
            budget_wrapper.get(
                "legacy_value"
            )
            or {}
        )

        smae_total = float(
            smae_value.get(
                "total_budget"
            )
            or 0
        )

        if smae_total > 0:
            automatic_source = "smae"
        elif legacy_value:
            automatic_source = "legacy"
        else:
            automatic_source = "smae"

        self.budget_source = (
            automatic_source
        )
        self.budget_update_available = False

        self._load_budget({
            **content,
            "budget": {
                **budget_wrapper,
                "source": (
                    automatic_source
                ),
                "cms_value": None,
                "update_available": False,
            },
        })

    @rx.event
    def set_total_budget(
        self,
        value: str,
    ):
        self.total_budget = value
        self.budget_source = "cms"

    @rx.event
    def set_total_metas(
        self,
        value: str,
    ):
        self.total_metas = value
        self.budget_source = "cms"

    def _update_axis(
        self,
        index: int,
        field: str,
        value: str,
    ) -> None:
        rows = [
            dict(row)
            for row in (
                self.axes_budget
            )
        ]

        if (
            0
            <= index
            < len(rows)
        ):
            rows[
                index
            ][
                field
            ] = value

            self.axes_budget = rows
            self.budget_source = "cms"

    @rx.event
    def update_axis_field(
        self,
        index: int,
        field: str,
        value: str,
    ):
        self._update_axis(
            index,
            field,
            value,
        )

    @rx.event
    def add_axis(
        self,
    ):
        self.axes_budget = [
            *self.axes_budget,
            {
                "name": "",
                "color": "",
                "meta_count": "0",
                "budget": "0",
            },
        ]
        self.budget_source = "cms"

    @rx.event
    def remove_axis(
        self,
        index: int,
    ):
        self.axes_budget = [
            dict(row)
            for position, row
            in enumerate(
                self.axes_budget
            )
            if position != index
        ]
        self.budget_source = "cms"

    # ========================================================
    # APRESENTAÇÃO / MÍDIA
    # ========================================================

    @rx.event
    def set_updated_label(
        self,
        value: str,
    ):
        self.updated_label = value

    @rx.event
    def set_total_card_title(
        self,
        value: str,
    ):
        self.total_card_title = value

    @rx.event
    def set_total_card_subtitle(
        self,
        value: str,
    ):
        self.total_card_subtitle = value

    @rx.event
    def set_axis_description(
        self,
        axis_key: str,
        value: str,
    ):
        if axis_key == "universo":
            self.axis_universo_description = value
        elif axis_key == "viver":
            self.axis_viver_description = value
        elif axis_key == "cidade":
            self.axis_cidade_description = value
        elif axis_key == "capital":
            self.axis_capital_description = value

    @rx.event
    def set_axis_color(
        self,
        axis_key: str,
        value: str,
    ):
        if axis_key == "universo":
            self.axis_universo_color = value
        elif axis_key == "viver":
            self.axis_viver_color = value
        elif axis_key == "cidade":
            self.axis_cidade_color = value
        elif axis_key == "capital":
            self.axis_capital_color = value

    @rx.event
    def move_axis(
        self,
        axis_key: str,
        direction: int,
    ):
        rows = list(
            self.axis_order
        )

        if axis_key not in rows:
            return

        index = rows.index(
            axis_key
        )
        new_index = (
            index
            + int(direction)
        )

        if not (
            0 <= new_index < len(rows)
        ):
            return

        rows[index], rows[new_index] = (
            rows[new_index],
            rows[index],
        )
        self.axis_order = rows

    @rx.event
    def set_metric_value(
        self,
        key: str,
        value: str,
    ):
        config = {
            "reached": (
                "Metas atingidas",
                "1",
            ),
            "more50": (
                "Metas com 50% ou mais de execução",
                "2",
            ),
            "progress": (
                "Metas em progresso e/ou atingidas",
                "3",
            ),
            "execution": (
                "Execução total do PdM",
                "4",
            ),
            "committed": (
                "Recursos Empenhados",
                "5",
            ),
            "actions": (
                "Ações estratégicas concluídas",
                "6",
            ),
            "actions_total": (
                "Total de ações estratégicas",
                "7",
            ),
        }

        if key not in config:
            return

        name, order = config[key]
        rows = [
            dict(row)
            for row in self.know_items
        ]

        target_index = None
        canonical = name.casefold()

        keyword_map = {
            "reached": ("atingid",),
            "more50": ("50", "execu"),
            "progress": ("progresso", "atingid"),
            "execution": ("execução", "total"),
            "committed": ("empenhad",),
            "actions": ("ações", "conclu"),
            "actions_total": ("total", "ações"),
        }

        keywords = keyword_map.get(
            key,
            (),
        )

        for index, row in enumerate(rows):
            current = str(
                row.get("name") or ""
            ).casefold()

            exact = current == canonical
            semantic = bool(keywords) and all(
                token in current
                for token in keywords
            )

            if exact or semantic:
                target_index = index
                break

        if target_index is None:
            rows.append({
                "name": name,
                "value": value,
                "order": order,
            })
        else:
            rows[target_index][
                "value"
            ] = value

        self.know_items = rows

    @rx.event
    def toggle_advanced(
        self,
    ):
        self.advanced_open = (
            not self.advanced_open
        )

    @rx.event
    def set_commitment_label(
        self,
        value: str,
    ):
        self.commitment_label = value

    @rx.event
    def set_monitor_title(
        self,
        value: str,
    ):
        self.monitor_title = value

    @rx.event
    def set_monitor_label(
        self,
        key: str,
        value: str,
    ):
        if key == "more50":
            self.monitor_more50_label = value
        elif key == "progress":
            self.monitor_progress_label = value
        elif key == "actions":
            self.monitor_actions_label = value
        elif key == "actions_total":
            self.monitor_actions_total_label = value
        elif key == "reached":
            self.monitor_reached_label = value
        elif key == "execution":
            self.monitor_execution_label = value

    @rx.event
    def open_media_picker(
        self,
        target: str,
    ):
        self.media_picker_target = str(
            target
        )
        self.media_search = ""
        self.icon_upload_name = ""
        self.icon_upload_alt_text = ""
        self._reload_media_assets()
        self.media_picker_open = True

    @rx.event
    def close_media_picker(
        self,
    ):
        self.media_picker_open = False
        self.media_picker_target = ""
        self.media_search = ""
        self.icon_upload_name = ""
        self.icon_upload_alt_text = ""

    @rx.event
    def set_media_search(
        self,
        value: str,
    ):
        self.media_search = value
        self._reload_media_assets()

    @rx.event
    def set_icon_upload_name(
        self,
        value: str,
    ):
        self.icon_upload_name = value

    @rx.event
    def set_icon_upload_alt_text(
        self,
        value: str,
    ):
        self.icon_upload_alt_text = value

    @rx.event
    def select_media_icon(
        self,
        asset_id: str,
    ):
        asset = get_asset(
            _parse_int(
                asset_id
            )
        )

        if (
            asset is None
            or asset.media_type
            != "image"
        ):
            self.error_message = (
                "A mídia selecionada não está disponível."
            )
            return

        rows = self._get_icon_rows(
            self.media_picker_target
        )

        media_id = str(
            int(asset.id or 0)
        )

        if any(
            row.get(
                "media_id"
            )
            == media_id
            for row in rows
        ):
            self.success_message = (
                "Esse ícone já está adicionado."
            )
            return

        rows.append(
            self._serialize_media(
                asset
            )
        )

        self._set_icon_rows(
            self.media_picker_target,
            rows,
        )
        self.success_message = (
            "Ícone adicionado ao painel."
        )

    @rx.event
    def remove_icon(
        self,
        target: str,
        index: int,
    ):
        rows = self._get_icon_rows(
            target
        )

        self._set_icon_rows(
            target,
            [
                row
                for position, row
                in enumerate(rows)
                if position != index
            ],
        )

    @rx.event
    def move_icon(
        self,
        target: str,
        index: int,
        direction: int,
    ):
        rows = self._get_icon_rows(
            target
        )

        new_index = (
            int(index)
            + int(direction)
        )

        if not (
            0
            <= int(index)
            < len(rows)
            and 0
            <= new_index
            < len(rows)
        ):
            return

        rows[
            int(index)
        ], rows[
            new_index
        ] = (
            rows[new_index],
            rows[int(index)],
        )

        self._set_icon_rows(
            target,
            rows,
        )

    @rx.event
    async def upload_icon(
        self,
        files: list[rx.UploadFile],
    ):
        if not can_access(
            self.current_user_role,
            Permission.MEDIA_ADD,
        ):
            self.error_message = (
                "Seu perfil não pode adicionar mídias."
            )
            return

        if not self.icon_upload_name.strip():
            self.error_message = (
                "Informe o nome/chave do novo ícone."
            )
            return

        if len(
            files or []
        ) != 1:
            self.error_message = (
                "Selecione exatamente uma imagem."
            )
            return

        self.icon_uploading = True
        self.error_message = ""

        try:
            file = files[0]
            content = await file.read()

            asset = save_asset(
                original_name=(
                    file.filename
                    or "icone"
                ),
                content=content,
                name=(
                    self.icon_upload_name
                    .strip()
                ),
                folder="icons",
                alt_text=(
                    self.icon_upload_alt_text
                    .strip()
                ),
                description=(
                    "Ícone enviado pela Visão Geral do CMS."
                ),
                actor_user_id=(
                    self._actor_user_id()
                ),
            )

            rows = self._get_icon_rows(
                self.media_picker_target
            )
            rows.append(
                self._serialize_media(
                    asset
                )
            )
            self._set_icon_rows(
                self.media_picker_target,
                rows,
            )

            self.icon_upload_name = ""
            self.icon_upload_alt_text = ""
            self._reload_media_assets()

            self.success_message = (
                "Novo ícone enviado e vinculado ao painel."
            )

        except Exception as error:
            print(
                "Erro ao enviar ícone da Visão Geral: "
                f"{error}"
            )
            self.error_message = str(
                error
            )

        finally:
            self.icon_uploading = False

    # ========================================================
    # CONHEÇA METAS
    # ========================================================

    @rx.event
    def set_know_title(
        self,
        value: str,
    ):
        self.know_title = value

    def _update_know_item(
        self,
        index: int,
        field: str,
        value: str,
    ) -> None:
        rows = [
            dict(row)
            for row in (
                self.know_items
            )
        ]

        if (
            0
            <= index
            < len(rows)
        ):
            rows[
                index
            ][
                field
            ] = value

            self.know_items = rows

    @rx.event
    def update_know_item(
        self,
        index: int,
        field: str,
        value: str,
    ):
        self._update_know_item(
            index,
            field,
            value,
        )

    @rx.event
    def add_know_item(
        self,
    ):
        self.know_items = [
            *self.know_items,
            {
                "name": "",
                "value": "",
                "order": str(
                    len(
                        self.know_items
                    )
                    + 1
                ),
            },
        ]

    @rx.event
    def remove_know_item(
        self,
        index: int,
    ):
        self.know_items = [
            dict(row)
            for position, row
            in enumerate(
                self.know_items
            )
            if position != index
        ]

    @rx.event
    def set_publication_note(
        self,
        value: str,
    ):
        self.publication_note = value

    # ========================================================
    # SAVE / PUBLISH
    # ========================================================

    @rx.event
    def save_draft(
        self,
    ):
        if not self._require_edit():
            return

        if self.section_id is None:
            return

        self.saving = True
        self.error_message = ""
        self.success_message = ""

        try:
            save_section_draft(
                section_id=(
                    self.section_id
                ),
                content=(
                    self._build_content()
                ),
                actor_user_id=(
                    self.current_user_id
                    or 0
                ),
            )

            self._load_section()

            self._audit(
                action=(
                    "SITE_META_OVERVIEW_UPDATED"
                ),
                entity_type=(
                    "cms_section"
                ),
                entity_id=(
                    self.section_id
                ),
                description=(
                    "Rascunho da Visão Geral "
                    "das Metas atualizado."
                ),
            )

            self.success_message = (
                "Rascunho salvo com sucesso."
            )

        except Exception as error:
            print(
                "Erro ao salvar Visão Geral CMS: "
                f"{error}"
            )

            self.error_message = (
                "Não foi possível salvar "
                "o rascunho."
            )

        finally:
            self.saving = False

    @rx.event
    def publish(
        self,
    ):
        if not self._require_publish():
            return

        if self.section_id is None:
            return

        self.publishing = True
        self.error_message = ""
        self.success_message = ""

        try:
            # Garante que a tela atual está no draft.
            save_section_draft(
                section_id=(
                    self.section_id
                ),
                content=(
                    self._build_content()
                ),
                actor_user_id=(
                    self.current_user_id
                    or 0
                ),
            )

            _, version = publish_section(
                section_id=(
                    self.section_id
                ),
                actor_user_id=(
                    self.current_user_id
                    or 0
                ),
                note=(
                    self.publication_note
                ),
            )

            self.publication_note = ""

            self._load_section()

            self._audit(
                action=(
                    "SITE_META_OVERVIEW_PUBLISHED"
                ),
                entity_type=(
                    "cms_section"
                ),
                entity_id=(
                    self.section_id
                ),
                description=(
                    "Visão Geral das Metas "
                    f"publicada na versão "
                    f"{version.version_number}."
                ),
            )

            self.success_message = (
                "Visão Geral publicada com sucesso."
            )

        except Exception as error:
            print(
                "Erro ao publicar Visão Geral CMS: "
                f"{error}"
            )

            self.error_message = (
                "Não foi possível publicar "
                "a Visão Geral."
            )

        finally:
            self.publishing = False
