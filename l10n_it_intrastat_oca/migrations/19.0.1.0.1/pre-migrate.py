# Copyright (C) 2026 Giuseppe Borruso - Dinamiche Aziendali srl
#  License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    openupgrade.rename_fields(
        env,
        [
            (
                "product.category",
                "product.category",
                "intrastat_code_id",
                "l10n_it_intrastat_code_id",
            ),
            (
                "product.template",
                "product.template",
                "intrastat_code_id",
                "l10n_it_intrastat_code_id",
            ),
            (
                "account.invoice.intrastat",
                "account.invoice.intrastat",
                "intrastat_code_id",
                "l10n_it_intrastat_code_id",
            ),
        ],
    )
