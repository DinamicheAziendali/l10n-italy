# Copyright (C) 2026 Giuseppe Borruso - Dinamiche Aziendali srl
#  License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    specs = []
    for kind in ("sale", "purchase"):
        for n in range(1, 5):
            model = f"account.intrastat.statement.{kind}.section{n}"
            specs.append(
                (
                    model,
                    model.replace(".", "_"),
                    "intrastat_code_id",
                    "l10n_it_intrastat_code_id",
                )
            )
    openupgrade.rename_fields(env, specs)
