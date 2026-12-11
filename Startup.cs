using System;
using System.Collections.Generic;
using System.Linq;

namespace arenabreakoutinfiniteoverlay2026;

public static class BuildInfo
{
    public const string Version = "6jqz-d88593";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// ue77-2ff4
