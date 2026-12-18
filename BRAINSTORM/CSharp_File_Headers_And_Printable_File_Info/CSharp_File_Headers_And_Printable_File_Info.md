<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# CSharp_File_Headers_And_Printable_File_Info

| Key | Value |
|---|---|
| Topic | CSharp_File_Headers_And_Printable_File_Info |
| Created By | Claude (Fable 5.2) |
| State | Open |
| Started | 2026-12-18 12:52 |
| Last saved | 2026-12-18 12:52 |
| Rules at last save | AIUPR-1.88, SHA-256 18e239f55ba688d59e8d4a4e112358095e806b263387fce7e7470d03e9b32c9b |
| Affects | Not decided. The idea is about the owner's C# code: rssStripper and the shared projects csSQL, MyMediaLib and MyCS_Utilities. It may touch AIUPR section 7 rule 1 (file header) and the owner's TuneCode skill. |
| Became | none |

## Idea

Owner's title for this topic: "C# FILE HEADERS AND PRINTABLE FILE INFO". The topic name above uses only the characters a topic name may hold.

The owner wants a way, when running a C# program with F5 in debug mode, to print on demand the version of an object or class.

First form, in the owner's words: a public variable named `VER` in each class, holding a version number that can be read anywhere. The owner's example:

```text
MyMediaLibDataBaseRSS.VER = "1.1.1", MyDbaseCls.VER="2.2.2"
print(sqlRss.VER) = "2.2.2"
print(dbRss.VER) = "1.1.1"
```

Second form, in the owner's words: for the file headers, maybe a "dictionary/hash list/what ever" which all files have. The owner's example:

```text
print(dbRss.INFO);
** dbRss.INFO **
Ver: 3.3.3    |    File: csSQL.cs    |    From Project: csSQL

print(vidDownloader.INFO);
** vidDownloader.INFO **
Ver: 1.2.3    |    File: VideoDownload.cs    |    From Project: MyMediaLib
```

### What the files hold now

Every line in this part is [V] the owner's package `rssStripper_Handoff_20261217.zip`, read by Claude (Fable 5.2) in the chat on 2026-12-18.

- The package holds 58 C# files: rssStripper 6, csSQL 1, MyMediaLib 29, MyCS_Utilities 16, rtorrent-csharp 6.
- None of the 58 files has a file header. `Main.cs` (rssStripper) and `Config.cs` (MyCS_Utilities) start with a commented-out `using` line, which is not a header.
- The files declare 83 classes. 12 of them are static classes.
- 4 classes inherit from another class in the package: `MyDbaseCls` from `SqlHelper`, `MyDiscogs` from `MyMusicAPI`, and `TorrentDMultiCallCommand` and `TorrentFMultiCallCommand` from `TorrentCommand`.
- No class has a member named `VER` or `INFO`.
- `Config.cs` and `CommandLineParser.cs` in MyCS_Utilities already read the assembly version of the running program.
- Project references: rssStripper references csSQL, MyCS_Utilities and MyMediaLib. MyMediaLib references csSQL, MyCS_Utilities and the rtorrent project. csSQL and MyCS_Utilities have no project reference.
- All four project files of rssStripper, csSQL, MyMediaLib and MyCS_Utilities target `net9.0`.
- Some classes are filled from JSON text (`ShowDTO`, `SeasonDTO`, `EpisodesDTO`, `MovieDTO`, `HandBrak_DTO`, `GitResponce`), and `VideoInfo` is filled by property name.
- In `worker.cs`, `vidDownloader.dbRss` is used to call a method that is in `DataBaseRss.cs` (class `MyMediaLibDataBaseRSS`, MyMediaLib). So with the owner's second example, `dbRss.INFO` would name `DataBaseRss.cs` and MyMediaLib; the csSQL line would come from an `MyDbaseCls` object such as `sqlRss`.

### Ideas from the chat (Claude, not decided)

Every statement about C#, .NET or Visual Studio in this part is from memory and not verified; each one carries [M]. Check Microsoft's C# documentation before relying on any of them.

1. **An `INFO` property in each class.** Each class carries its own line, typed by hand, for example `public string INFO => "Ver: 3.3.3    |    File: csSQL.cs    |    From Project: csSQL";`. The same facts then serve as the file header, and the program can read them.
    - [M] A static class can hold only static members, so the 12 static classes would need `public static string INFO`, read from the class name (for example `MyUtils.INFO`).
    - [M] One name cannot be read both from the class name and from an object: a static member cannot be reached through an object (compiler error CS0176), and a class cannot have two members with the same name. So `MyDbaseCls.VER` and `sqlRss.VER` cannot both work for one class.
2. **The print function adds the title line.** [M] From C# 10 on, the `CallerArgumentExpression` attribute gives a function the source text of what was passed to it, so a new function called as `pInfo(dbRss.INFO);` can print `** dbRss.INFO **` above the line. [M] An object cannot find out the name of the variable that holds it, so the title cannot come from `INFO` itself.
3. **The compiler fills in file and project.** [M] `CallerFilePath` gives the path of the source file at build time, and [M] `GetType().Assembly.GetName().Name` gives the project (assembly) name, so only the version would be typed by hand.
    - [M] `CallerFilePath` compiles the full path of the build machine into the program.
    - It needs a small helper function. csSQL has no project reference to MyCS_Utilities (see above), so one shared helper would need a new project reference, or a copy of the helper in each project.
4. **The debugger shows it without printing.** [M] A `DebuggerDisplay("{INFO}")` attribute on a class makes Visual Studio show `INFO` when the owner hovers over the object or looks at it in Locals or Watch. [M] With idea 1 alone, typing `dbRss.INFO` in the Immediate window also shows it.
5. **One call that lists everything.** [M] A function that walks all loaded assemblies by reflection and prints every class's `INFO`, for example when the program is started with its debug switch.

Claude's suggestion in the chat (a suggestion, not a decision): idea 1 typed by hand, idea 2 for the title line, idea 4 on the main classes, and idea 3 left out unless hand-typed file names become a problem.

## Decided

None.

## Open

- Which form: read from the object (the owner's print examples), read from the class name, or object for ordinary classes and class name for the 12 static ones?
- Which classes get it: all 83, or the main class of each file? Are the data classes filled from JSON or by property name left out?
- Parent and child: of `MyDbaseCls` and `SqlHelper` (and the other 3 pairs), which one carries it?
- Is the version per class or per file, and what is each starting number?
- Who raises a version number, and when?
- Is a file header comment added as well, or does `INFO` replace it? What goes in the header? AIUPR section 7 rule 1 already asks for a file header with the tag legend, name, version, date, usage and a history line per version.
- Is the file name typed by hand or filled in by the compiler (idea 3)?
- Is a debug-only list of every class's `INFO` wanted (idea 5)?
- 52 of the 58 files are in shared projects that other programs use. How are those changes approved and rolled out?
- Does this stay project work in the owner's C# projects, or does part of it become a rules request?

## Next step

The owner answers the Open questions. Nothing is built from this topic: a topic never authorizes work.

## References

None.

## History

- 2026-12-18 12:52 by Claude (Fable 5.2): Topic created from the chat.
