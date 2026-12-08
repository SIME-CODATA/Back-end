from __future__ import annotations

from copy import deepcopy
from typing import Any

import reflex as rx
from sqlmodel import select

from Back_end.media_library.service import (
    get_asset,
    public_asset_url,
)
from Back_end.site_cms.models import (
    CmsMetaContent,
    CmsPage,
    CmsSection,
)
from Back_end.site_cms.modules.metas.code import (
    canonical_meta_code,
)
from Back_end.site_cms.modules.metas.overview_seed import (
    default_overview_presentation,
)
from Back_end.site_cms.modules.metas.overview_service import (
    get_effective_budget,
)


def _page_sections(
    page_key: str,
) -> dict[str, Any]:
    with rx.session() as session:
        page = session.exec(
            select(CmsPage).where(
                CmsPage.key == page_key,
                CmsPage.is_active == True,  # noqa: E712
            )
        ).first()

        if page is None or page.id is None:
            return {}

        sections = list(
            session.exec(
                select(CmsSection)
                .where(
                    CmsSection.page_id == page.id,
                    CmsSection.enabled == True,  # noqa: E712
                )
                .order_by(
                    CmsSection.position,
                    CmsSection.id,
                )
            ).all()
        )

    return {
        section.key: dict(
            section.published_content
            or {}
        )
        for section in sections
    }


def get_public_home() -> dict[str, Any]:
    return _page_sections(
        "home"
    )


def get_public_single_page(
    page_key: str,
    section_key: str,
) -> dict[str, Any] | None:
    sections = _page_sections(
        page_key
    )

    content = sections.get(
        section_key
    )

    if content is None:
        return None

    return content


def list_public_metas() -> list[dict[str, Any]]:
    with rx.session() as session:
        rows = list(
            session.exec(
                select(
                    CmsMetaContent
                )
            ).all()
        )

    result = []

    for row in rows:
        content = dict(
            row.published_content
            or {}
        )

        if not content:
            continue

        result.append({
            "codigo": row.meta_code,
            "titulo": str(
                content.get(
                    "title"
                )
                or ""
            ),
            "eixo": str(
                content.get(
                    "axis_name"
                )
                or ""
            ),
            "cor_eixo": str(
                content.get(
                    "axis_primary_color"
                )
                or ""
            ),
        })

    def sort_key(
        item: dict[str, Any],
    ):
        raw = str(
            item.get(
                "codigo"
            )
            or ""
        )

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

    return sorted(
        result,
        key=sort_key,
    )


def get_public_meta(
    code: str,
) -> dict[str, Any] | None:
    normalized = (
        canonical_meta_code(
            code
        )
    )

    with rx.session() as session:
        row = session.exec(
            select(
                CmsMetaContent
            ).where(
                CmsMetaContent.meta_code
                == normalized
            )
        ).first()

    if (
        row is None
        or not row.published_content
    ):
        return None

    return {
        "codigo": row.meta_code,
        **dict(
            row.published_content
        ),
    }


def _order_sort_key(
    value: Any,
) -> tuple[int, int | str]:
    raw = str(
        value or ""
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


def _public_budget(
    content: dict[str, Any],
) -> dict[str, Any]:
    budget = get_effective_budget(
        content
    )

    return {
        "orcamento_total": (
            budget.get(
                "total_budget"
            )
            or 0
        ),
        "total_metas": (
            budget.get(
                "total_metas"
            )
            or 0
        ),
        "orcamentos_por_eixo": [
            {
                "nome": str(
                    item.get(
                        "name"
                    )
                    or ""
                ),
                "cor_principal": str(
                    item.get(
                        "color"
                    )
                    or ""
                ),
                "qtd_metas": (
                    item.get(
                        "meta_count"
                    )
                    or 0
                ),
                "orcamento": (
                    item.get(
                        "budget"
                    )
                    or 0
                ),
            }
            for item in (
                budget.get(
                    "axes"
                )
                or []
            )
        ],
    }


def _public_know_metas(
    content: dict[str, Any],
) -> dict[str, Any]:
    know = (
        content.get(
            "know_metas"
        )
        or {}
    )

    items = [
        {
            "nome": str(
                item.get(
                    "name"
                )
                or ""
            ),
            "valor": str(
                item.get(
                    "value"
                )
                or ""
            ),
            "ordem": str(
                item.get(
                    "order"
                )
                or ""
            ),
        }
        for item in (
            know.get(
                "items"
            )
            or []
        )
    ]

    items.sort(
        key=lambda item: (
            _order_sort_key(
                item.get(
                    "ordem"
                )
            )
        )
    )

    return {
        "titulo": str(
            know.get(
                "title"
            )
            or ""
        ),
        "list_conheca_metas": items,
        "tipo": "list",
    }


def _public_icons(
    specs: list[dict[str, Any]] | None,
) -> list[dict[str, Any]]:
    result: list[
        dict[str, Any]
    ] = []

    ordered = sorted(
        list(specs or []),
        key=lambda item: int(
            item.get(
                "order"
            )
            or 0
        ),
    )

    for spec in ordered:
        try:
            media_id = int(
                spec.get(
                    "media_id"
                )
                or 0
            )
        except (
            TypeError,
            ValueError,
        ):
            continue

        if media_id <= 0:
            continue

        asset = get_asset(
            media_id
        )

        if asset is None:
            continue

        result.append({
            "media_id": media_id,
            "name": str(
                asset.name or ""
            ),
            "folder": str(
                asset.folder or ""
            ),
            "alt_text": str(
                asset.alt_text or ""
            ),
            "url": str(
                public_asset_url(
                    media_id
                )
            ),
            "order": len(
                result
            ) + 1,
        })

    return result


def _merge_presentation(
    content: dict[str, Any],
) -> dict[str, Any]:
    presentation = (
        default_overview_presentation()
    )

    custom = deepcopy(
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
        block = deepcopy(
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

    custom_axes = list(
        custom.get(
            "axes"
        )
        or []
    )

    for item in custom_axes:
        key = str(
            item.get(
                "key"
            )
            or ""
        )

        if key in default_axes:
            default_axes[
                key
            ].update(
                item
            )

    presentation[
        "axes"
    ] = sorted(
        list(
            default_axes.values()
        ),
        key=lambda axis: int(
            axis.get(
                "order"
            )
            or 999
        ),
    )

    monitor = deepcopy(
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
        block = deepcopy(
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

    return presentation


def _public_presentation(
    content: dict[str, Any],
) -> dict[str, Any]:
    presentation = (
        _merge_presentation(
            content
        )
    )

    total = (
        presentation.get(
            "total_card"
        )
        or {}
    )

    commitment = (
        presentation.get(
            "commitment"
        )
        or {}
    )

    monitor = (
        presentation.get(
            "monitor"
        )
        or {}
    )

    public_axes = []

    for item in (
        presentation.get(
            "axes"
        )
        or []
    ):
        public_axes.append({
            "key": str(
                item.get(
                    "key"
                )
                or ""
            ),
            "name": str(
                item.get(
                    "name"
                )
                or ""
            ),
            "description": str(
                item.get(
                    "description"
                )
                or ""
            ),
            "color": str(
                item.get(
                    "color"
                )
                or ""
            ),
            "order": (
                item.get(
                    "order"
                )
                or len(public_axes) + 1
            ),
            "icons": (
                _public_icons(
                    item.get(
                        "icons"
                    )
                )
            ),
        })

    def monitor_block(
        key: str,
    ) -> dict[str, Any]:
        block = (
            monitor.get(
                key
            )
            or {}
        )

        result = {
            "label": str(
                block.get(
                    "label"
                )
                or ""
            ),
            "icons": (
                _public_icons(
                    block.get(
                        "icons"
                    )
                )
            ),
        }

        if key == "actions":
            result[
                "total_label"
            ] = str(
                block.get(
                    "total_label"
                )
                or "TOTAL"
            )

        return result

    return {
        "updated_label": str(
            presentation.get(
                "updated_label"
            )
            or ""
        ),
        "total_card": {
            "title": str(
                total.get(
                    "title"
                )
                or ""
            ),
            "subtitle": str(
                total.get(
                    "subtitle"
                )
                or ""
            ),
            "icons": (
                _public_icons(
                    total.get(
                        "icons"
                    )
                )
            ),
        },
        "axes": public_axes,
        "commitment": {
            "label": str(
                commitment.get(
                    "label"
                )
                or ""
            ),
            "icons": (
                _public_icons(
                    commitment.get(
                        "icons"
                    )
                )
            ),
        },
        "monitor": {
            "title": str(
                monitor.get(
                    "title"
                )
                or ""
            ),
            "icons": (
                _public_icons(
                    monitor.get(
                        "icons"
                    )
                )
            ),
            "more50": monitor_block(
                "more50"
            ),
            "progress": monitor_block(
                "progress"
            ),
            "actions": monitor_block(
                "actions"
            ),
            "reached": monitor_block(
                "reached"
            ),
            "execution": monitor_block(
                "execution"
            ),
        },
    }


def get_public_overview() -> dict[str, Any] | None:
    sections = _page_sections(
        "metas_overview"
    )

    content = sections.get(
        "overview"
    )

    if content is None:
        return None

    return {
        "orcamento_geral": (
            _public_budget(
                content
            )
        ),
        "conheca_metas": (
            _public_know_metas(
                content
            )
        ),
        "apresentacao": (
            _public_presentation(
                content
            )
        ),
    }


def get_public_overview_budget() -> dict[str, Any] | None:
    sections = _page_sections(
        "metas_overview"
    )

    content = sections.get(
        "overview"
    )

    if content is None:
        return None

    return _public_budget(
        content
    )


def get_public_know_metas() -> dict[str, Any] | None:
    sections = _page_sections(
        "metas_overview"
    )

    content = sections.get(
        "overview"
    )

    if content is None:
        return None

    return _public_know_metas(
        content
    )
