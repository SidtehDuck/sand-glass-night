/*
    SPDX-FileCopyrightText: 2021 Vlad Zahorodnii <vlad.zahorodnii@kde.org>

    SPDX-License-Identifier: GPL-2.0-or-later
*/

#include "blur.h"

namespace KWin
{

KWIN_EFFECT_FACTORY_SUPPORTED_ENABLED(SandGlassEffect,
                                      "metadata.json",
                                      return SandGlassEffect::supported();
                                      ,
                                      return SandGlassEffect::enabledByDefault();)

} // namespace KWin

#include "main.moc"
