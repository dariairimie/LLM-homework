book_summaries_dict = {
    "1984": (
        "George Orwell's novel describes a dystopian society under total state control. "
        "People are constantly watched by 'Big Brother', and free thought is a crime. "
        "Winston Smith, the main character, tries to resist this oppressive regime. "
        "It’s a story about freedom, truth, and ideological manipulation."
    ),
    "The Hobbit": (
        "Bilbo Baggins, a comfort-loving hobbit, is unexpectedly invited on a quest "
        "to recover a treasure guarded by the dragon Smaug. Along the journey, he discovers "
        "his inner courage and resourcefulness. The story is filled with magical creatures, "
        "unexpected friendships, and tense moments."
    ),
    "Harry Potter and the Philosopher’s Stone": (
        "Harry Potter discovers he is a wizard and begins a new life at Hogwarts, a school of magic. "
        "There, he makes his first true friends and faces his first real dangers. "
        "While uncovering the mystery of the Philosopher’s Stone, Harry confronts evil "
        "and learns about his identity and past. The story emphasizes friendship, courage, and moral choices."
    ),
    "Pride and Prejudice": (
        "Elizabeth Bennet and Mr. Darcy overcome social misunderstandings and personal pride to truly understand and love each other. "
        "The novel is known for its witty dialogue, social irony, and emotional growth of the characters. "
        "It explores themes of social class, marriage, and self-awareness."
    ),
    "The Little Prince": (
        "A pilot stranded in the desert meets a mysterious boy from another planet. "
        "Through his stories, the Little Prince teaches valuable lessons about friendship, love, loss, and the meaning of life. "
        "The central message is that what is essential is invisible to the eye and understood only with the heart."
    ),
    "To Kill a Mockingbird": (
        "In a segregated Southern town, Scout and her brother Jem witness a racially charged trial. "
        "Their father, Atticus Finch, defends an innocent Black man accused of rape. "
        "The novel explores empathy, justice, and moral education through the eyes of children growing up in a deeply unjust society."
    ),
    "Dune": (
        "On the desert planet of Arrakis, Paul Atreides becomes the focus of an ancient prophecy. "
        "He navigates a world full of political intrigue, extreme ecology, and spiritual mysticism. "
        "As he fights for control of the valuable spice, Paul learns to balance destiny with responsibility."
    ),
    "The Name of the Wind": (
        "Kvothe tells the story of his life: from a gifted child to a student of magic, musician, and adventurer. "
        "In a world where stories and names hold real power, he seeks the truth about a mysterious force called the Chandrian. "
        "The novel blends legend, introspection, and personal growth with a love of knowledge and storytelling."
    ),
    "The Book Thief": (
        "Liesel, a girl living in Nazi Germany, finds comfort in books, which she steals and reads in secret. "
        "Narrated by Death, the story shows how words become both a weapon and a refuge during war. "
        "The novel explores themes of friendship, loss, and the power of language in a brutal historical setting."
    ),
    "All Quiet on the Western Front": (
        "Paul Bäumer, a young German soldier in World War I, transitions from youthful idealism to the trauma of trench warfare. "
        "He loses his innocence and confronts despair on the battlefield. "
        "The novel is a powerful reflection on camaraderie, alienation, and the futility of war."
    ),
    "Crime and Punishment": (
        "Raskolnikov, a student in Saint Petersburg, commits a murder to test his theory of moral superiority. "
        "Tormented by guilt, he begins an internal struggle full of delusion and self-confrontation. "
        "Dostoevsky’s novel explores the psychology of crime and the possibility of redemption through suffering."
    ),
    "The War of the Worlds": (
        "An alien invasion shocks humanity, challenging its belief in dominance. "
        "As society descends into chaos, the novel reveals the fragility of civilization. "
        "H.G. Wells uses this story to critique imperialism and reflect on science, survival, and fear of the unknown."
    )
}

def get_summary_by_title(title: str) -> str:
    return book_summaries_dict.get(title, "The detailed summary for this book is not available")