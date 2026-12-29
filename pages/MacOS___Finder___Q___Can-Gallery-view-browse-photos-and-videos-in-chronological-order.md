logseq-entity:: [[Logseq/Entity/Question]]

- # Can [[MacOS]] Finder's Gallery view browse photos and videos in chronological order?
	- ## [[My Notes]]
		- **Observed 2026-12-29 on macOS 27.3.1,** in a folder of 43 JPEG, HEIC and MOV files. Gallery view's View Options ([[⌘]] + [[Key/J]]) showed Sort By set to Date Created and had no Group By field.
		- ExifTool showed every file's creation date on disk equal to its capture time: EXIF `DateTimeOriginal` with `OffsetTimeOriginal` for photos, QuickTime `CreationDate` for videos.
		- Five files came from a second device. Their IMG numbers were higher, but their capture times fell between the first device's. Gallery view showed and stepped through these in name order, both in the row of thumbnails and with the Left and Right Arrow keys, not by Date Created.
	- ## [[AI Answer]]
		- **Short answer:** Apple says Gallery view sorts by Date Created, but on macOS 27.3.1 it was seen keeping name order for files whose names and dates disagree, even though their creation dates were correct. That looks like a Finder bug; it is not yet reproduced on synthetic files. To browse in date order now, make clone copies whose names start with the capture time, and sort them by Name.
		- [[Answer/Official]] from [Sort and arrange items in the Finder on Mac – Apple Support](https://support.apple.com/en-ke/guide/mac-help/mchlp1745/mac)
			- "In any view, choose View > Show View Options in the menu bar. Click the Sort By pop-up menu, then choose the sort order, such as Date Modified or Name."
			- "In List view, move the pointer over the column name you want to sort by, then click it. Click the column name again to reverse the sort order." The page gives no way to reverse the order in the other views.
		- [[Answer/Official]] from [Change how folders are displayed in the Finder on Mac – Apple Support](https://support.apple.com/en-sg/guide/mac-help/mchldaafb302/27/mac/27)
			- In Gallery view, "a large preview of the current item is shown above the row"; the Left and Right Arrow keys move through the row. "Each view has various options."
		- **Workaround: clone, rename, sort by Name.** Verified 2026-12-29 on APFS with the synthetic fixture below. Run it in an empty folder of its own, with the photos' folder as `src`:
			- ~~~bash
			  src=/path/to/photos; out=/path/to/by-date
			  for f in "$src"/*; do
			    n=$(stat -f %SB -t %Y-%m-%d_%H%M%S "$f")_$(basename "$f")
			    cp -c -p "$f" "$out/$n" && cmp "$f" "$out/$n"
			  done
			  ~~~
			- `cp -c` makes an APFS clone, which takes no extra space until one copy changes. `cp -c -p` also keeps the dates; the fixture's clones kept their creation dates. `cmp` prints nothing when the copy's bytes match.
			- `stat -f %SB` reads the file's creation date. It stands in for the capture time only where the two match, as they did in the observed folder. Check with `exiftool -FileCreateDate -DateTimeOriginal -QuickTime:CreationDate <file>`.
			- In the copies folder, set Gallery view's Sort By to Name. Names that start with `YYYY-MM-DD_HHMMSS` sort in time order, so the thumbnails and the arrow keys agree.
		- **Which date Finder sorts by**
			- Finder's sort keys are `name`, `kind`, `dateLastOpened`, `dateAdded`, `dateModified`, `dateCreated`, `size` and `label` (tags), as Finder's view settings name them. None of them is a photo's capture date.
			- **Date Created** is the file's creation date on this disk. **Date Added** is when the file landed in its current folder. **Date Modified** is the last time the file's contents changed.
			- **Date taken** lives inside the file: EXIF `DateTimeOriginal` for photos, the creation date in a video's metadata. Spotlight copies it into `kMDItemContentCreationDate`, which Finder does not offer under Sort By.
			- A plain copy gets a new creation date. Verified: `cp <file> <folder>` run on three files in a loop gave them creation dates in the loop's order, 23 milliseconds apart. `cp -p` and `ditto` kept the original dates. So in other folders, copied photos can sort by Date Created in name order because their creation dates follow their names. That was ruled out for the observed folder.
		- **What is verified and what is not**
			- Verified: each view keeps its own sort. `defaults read com.apple.finder StandardViewSettings` holds separate `ListViewSettings` (`sortColumn`) and `GalleryViewSettings` (`arrangeBy`), so sorting by a List view column leaves Gallery view's sort as it was.
			- Verified: the workaround above, and the date behavior of a plain copy, `cp -p` and `ditto`.
			- Not verified: that Gallery view ignores Date Created for such files. Finder's order and its arrow keys could not be observed on the synthetic fixture, because driving Finder from a script needs macOS Automation or Accessibility permission.
			- Not verified: which way Gallery view runs for Date Created. A [Reddit thread in r/MacOS](https://www.reddit.com/r/MacOS/comments/1onxc28/sort_photos_in_finder_by_date_taken_ascending/) is said to report that Gallery view can't switch between oldest-first and newest-first; Reddit refused the fetch, so its contents are unread.
		- **Synthetic fixture for reproducing it:** seven files in two name series, captured 5 minutes apart in interleaved order: `IMG_0001.jpg`, `IMG_5001.jpg`, `IMG_0002.heic`, `IMG_5002.heic`, `IMG_0003.jpg`, `IMG_5003.mov`, `IMG_0004.heic`. HEIC from `sips -s format heic`, MOV from `ffmpeg`. ExifTool set each one's `DateTimeOriginal` and `OffsetTimeOriginal`, or QuickTime `CreateDate` for the MOV, and set `FileCreateDate` and `FileModifyDate` to the same time. Opening this folder in Gallery view, sorted by Date Created, shows whether Finder puts the 5000s between the 0000s.
