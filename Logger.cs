using System;
using System.Collections.Generic;
using System.Linq;

namespace toolvalheim2026;

public static class BuildInfo
{
    public const string Version = "w8de-9cd6cb";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// e38t-38e9
