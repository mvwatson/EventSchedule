Event Schedule

The purpose of this Python application is to download the content from a list of URLs. Image files will need to be scanned for text content. All the text is then analysed to find events. The output is a list of events with: Date, Time, Location, Venue, Artist, Genre, Date added, Date updated, (optional) if cancelled.

It is expected to use AI to scan for text content and analyse the text for events. API keys should use the dotenv library.

The initial URLs will be web sites. But the app will also have to deal with Facebook and Instagram content.

The list of URLs is in file urllist.txt. Read this to construct the in-memory list.