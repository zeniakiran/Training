# Music Playlist Manager
# Python 3 standard library only


# PART 1: Create the Playlist class
class Playlist:

    def __init__(self, playlist_name, music_genre):
        # Constructor to initialise playlist details
        self.name = playlist_name
        self.genre = music_genre
        self.songs = []

        print(f"'{self.name}' playlist for {self.genre} music created!")

    # PART 2: Add songs to the playlist
    def add_song(self, song_name):
        if song_name == "":
            print("Please enter a song name.")
        else:
            self.songs.append(song_name)
            print(f"{song_name} has been added to the playlist.")

    # PART 3: Remove songs from the playlist
    def remove_song(self, song_name):
        if song_name in self.songs:
            self.songs.remove(song_name)
            print(f"{song_name} has been removed from the playlist.")
        else:
            print(f"{song_name} could not be found.")

    # PART 4: Display all playlist songs
    def display(self):
        print(f"--- {self.name} | {self.genre} | Total songs: {len(self.songs)} ---")

        count = 1

        for track in self.songs:
            print(f"  {count}. {track}")
            count = count + 1

    # PART 5: Destructor
    def __del__(self):
        print(f"The playlist '{self.name}' has been deleted. See you again!")


# PART 6: Create a playlist object
playlist1 = Playlist("Road Trip Mix", "Pop")

# Display the menu repeatedly
while True:

    print("\n1. Add Song  2. Remove Song  3. View Playlist  4. Delete and Exit")

    user_choice = input("Select an option: ").strip()

    if user_choice == "1":
        playlist1.add_song(input("Enter song name: ").strip())

    elif user_choice == "2":
        playlist1.remove_song(input("Enter song to remove: ").strip())

    elif user_choice == "3":
        playlist1.display()

    elif user_choice == "4":
        # Delete the playlist object
        del playlist1
        break

    else:
        print("Invalid choice! Please select 1, 2, 3 or 4.")

print("Music playlist program has ended.")