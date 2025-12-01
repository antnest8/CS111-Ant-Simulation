import random
import re
import math
from pygame import math as pgmath
from pygame import Rect
class Ant:
    nameList = [
        'Liam', 'Olivia', 'Noah', 'Emma', 'Oliver', 'Charlotte', 'James', 'Amelia', 'Elijah', 'Sophia', 'Mateo', 'Mia', 'Theodore', 'Isabella', 'Henry', 'Ava', 'Lucas', 'Evelyn', 'William', 'Luna', 'Benjamin', 'Harper', 'Levi', 'Sofia', 'Sebastian', 'Camila', 'Jack', 'Eleanor', 'Ezra', 'Elizabeth', 'Michael', 'Violet', 'Daniel', 'Scarlett', 'Leo', 'Emily', 'Owen', 'Hazel', 'Samuel', 'Lily', 'Hudson', 'Gianna', 'Alexander', 'Aurora', 'Asher', 'Penelope', 'Luca', 'Aria', 'Ethan', 'Nora', 'John', 'Chloe', 'David', 'Ellie', 'Jackson', 'Mila', 'Joseph', 'Avery', 'Mason', 'Layla', 'Luke', 'Abigail', 'Matthew', 'Ella', 'Julian', 'Isla', 'Dylan', 'Eliana', 'Elias', 'Nova', 'Jacob', 'Madison', 'Maverick', 'Zoe', 'Gabriel', 'Ivy', 'Logan', 'Grace', 'Aiden', 'Lucy', 'Thomas', 'Willow', 'Isaac', 'Emilia', 'Miles', 'Riley', 'Grayson', 'Naomi', 'Santiago', 'Victoria', 'Anthony', 'Stella', 'Wyatt', 'Elena', 'Carter', 'Hannah', 'Jayden', 'Valentina', 'Ezekiel', 'Maya', 'Caleb', 'Zoey', 'Cooper', 'Delilah', 'Josiah', 'Leah', 'Charles', 'Lainey', 'Christopher', 'Lillian', 'Isaiah', 'Paisley', 'Nolan', 'Genesis', 'Cameron', 'Madelyn', 'Nathan', 'Sadie', 'Joshua', 'Sophie', 'Kai', 'Leilani', 'Waylon', 'Addison', 'Angel', 'Natalie', 'Lincoln', 'Josephine', 'Andrew', 'Alice', 'Roman', 'Ruby', 'Adrian', 'Claire', 'Aaron', 'Kinsley', 'Wesley', 'Everly', 'Ian', 'Emery', 'Thiago', 'Adeline', 'Axel', 'Kennedy', 'Brooks', 'Maeve', 'Bennett', 'Audrey', 'Weston', 'Autumn', 'Rowan', 'Athena', 'Christian', 'Eden', 'Theo', 'Iris', 'Beau', 'Anna', 'Eli', 'Eloise', 'Silas', 'Jade', 'Jonathan', 'Maria', 'Ryan', 'Caroline', 'Leonardo', 'Brooklyn', 'Walker', 'Quinn', 'Jaxon', 'Aaliyah', 'Micah', 'Vivian', 'Everett', 'Liliana', 'Robert', 'Gabriella', 'Enzo', 'Hailey', 'Parker', 'Sarah', 'Jeremiah', 'Savannah', 'Jose', 'Cora', 'Colton', 'Madeline', 'Luka', 'Natalia', 'Easton', 'Ariana', 'Landon', 'Lydia', 'Jordan', 'Lyla', 'Amir', 'Clara', 'Gael', 'Allison', 'Austin', 'Aubrey', 'Adam', 'Millie', 'Jameson', 'Melody', 'August', 'Ayla', 'Xavier', 'Serenity', 'Myles', 'Bella', 'Dominic', 'Skylar', 'Damian', 'Josie', 'Nicholas', 'Lucia', 'Jace', 'Daisy', 'Carson', 'Raelynn', 'Atlas', 'Eva', 'Adriel', 'Juniper', 'Kayden', 'Samantha', 'Hunter', 'Elliana', 'River', 'Eliza', 'Greyson', 'Rylee', 'Emmett', 'Nevaeh', 'Harrison', 'Hadley', 'Vincent', 'Alaia', 'Milo', 'Parker', 'Jasper', 'Julia', 'Giovanni', 'Amara', 'Jonah', 'Rose', 'Zion', 'Charlie', 'Connor', 'Ashley', 'Sawyer', 'Remi', 'Arthur', 'Georgia', 'Ryder', 'Adalynn', 'Archer', 'Melanie', 'Lorenzo', 'Amira', 'Declan', 'Margaret', 'Emiliano', 'Piper', 'Luis', 'Brielle', 'Diego', 'Mary', 'George', 'Freya', 'Evan', 'Cecilia', 'Jaxson', 'Esther', 'Carlos', 'Arya', 'Graham', 'Sienna', 'Juan', 'Summer', 'Kingston', 'Peyton', 'Nathaniel', 'Sage', 'Matteo', 'Valerie', 'Legend', 'Magnolia', 'Malachi', 'Emersyn', 'Jason', 'Catalina', 'Leon', 'Margot', 'Dawson', 'Everleigh', 'Bryson', 'Alina', 'Amari', 'Sloane', 'Calvin', 'Brianna', 'Ivan', 'Oakley', 'Chase', 'Valeria', 'Cole', 'Blakely', 'Ashton', 'Kehlani', 'Ace', 'Oaklynn', 'Arlo', 'Ximena', 'Dean', 'Isabelle', 'Brayden', 'Juliette', 'Jude', 'Emerson', 'Hayden', 'Amaya', 'Max', 'Elsie', 'Matias', 'Isabel', 'Rhett', 'Mackenzie', 'Jayce', 'Genevieve', 'Elliott', 'Anastasia', 'Alan', 'Reagan', 'Braxton', 'Katherine', 'Kaiden', 'Ember', 'Zachary', 'June', 'Jesus', 'Bailey', 'Emmanuel', 'Andrea', 'Adonis', 'Reese', 'Charlie', 'Wrenley', 'Judah', 'Gemma', 'Tyler', 'Ada', 'Elliot', 'Alani', 'Antonio', 'Callie', 'Emilio', 'Kaylee', 'Camden', 'Olive', 'Stetson', 'Rosalie', 'Maxwell', 'Myla', 'Ryker', 'Alana', 'Justin', 'Ariella', 'Kevin', 'Kaia', 'Messiah', 'Ruth', 'Finn', 'Arianna', 'Bentley', 'Sara', 'Ayden', 'Jasmine', 'Zayden', 'Phoebe', 'Felix', 'Adaline', 'Nicolas', 'River', 'Miguel', 'Hallie', 'Maddox', 'Adalyn', 'Beckett', 'Wren', 'Tate', 'Presley', 'Caden', 'Lilah', 'Beckham', 'Alora', 'Andres', 'Amy', 'Alejandro', 'Norah', 'Alex', 'Annie', 'Jesse', 'Zuri', 'Brody', 'Alexandra', 'Tucker', 'Sutton', 'Jett', 'Noelle', 'Barrett', 'Kylie', 'Knox', 'Molly', 'Hayes', 'Lia', 'Peter', 'Journee', 'Timothy', 'Leia', 'Joel', 'Evangeline', 'Edward', 'Lila', 'Griffin', 'Aspen', 'Xander', 'Saylor', 'Oscar', 'Khloe', 'Victor', 'Aitana', 'Abraham', 'Alaina', 'Brandon', 'Haven', 'Abel', 'Aliyah', 'Richard', 'Blake', 'Callum', 'Kimberly', 'Riley', 'Vera', 'Patrick', 'Ana', 'Karter', 'Kailani', 'Malakai', 'Tatum', 'Eric', 'Arabella', 'Grant', 'Diana', 'Israel', 'Selena', 'Milan', 'Kiara', 'Gavin', 'Harmony', 'Rafael', 'Lilith', 'Tatum', 'Rowan', 'Kairo', 'Delaney', 'Elian', 'Vivienne', 'Kyrie', 'Zara', 'Louis', 'Collins', 'Lukas', 'Harlow', 'Javier', 'Blair', 'Nico', 'Leila', 'Avery', 'Daphne', 'Rory', 'Faith', 'Aziel', 'Lennon', 'Ismael', 'Stevie', 'Jeremy', 'Mariana', 'Zayn', 'Kaylani', 'Cohen', 'Morgan', 'Simon', 'Juliana', 'Marcus', 'Gracie', 'Steven', 'Nyla', 'Mark', 'Miriam', 'Dallas', 'Daniela', 'Tristan', 'Dahlia', 'Lane', 'Brynlee', 'Blake', 'Rachel', 'Paul', 'Angela', 'Paxton', 'Lilly', 'Bryce', 'Kamila', 'Nash', 'Samara', 'Crew', 'Ryleigh', 'Kash', 'Taylor', 'Kenneth', 'Dakota', 'Omar', 'Lola', 'Colt', 'Talia', 'Lennox', 'Evie', 'King', 'Jordyn', 'Walter', 'Ophelia', 'Emerson', 'Camille', 'Phoenix', 'Gia', 'Jaylen', 'Milani', 'Derek', 'Lena', 'Muhammad', 'Elaina', 'Ellis', 'Malia', 'Kaleb', 'Elise', 'Preston', 'Celeste', 'Jorge', 'Londyn', 'Zane', 'Palmer', 'Kayson', 'Mabel', 'Cade', 'Octavia', 'Tobias', 'Sawyer', 'Otto', 'Jane', 'Kaden', 'Finley', 'Remington', 'Marley', 'Atticus', 'Adelaide', 'Finley', 'Lucille', 'Holden', 'Shiloh', 'Jax', 'Antonella', 'Cash', 'Ariel', 'Martin', 'Poppy', 'Ronan', 'Kali', 'Maximiliano', 'Elianna', 'Malcolm', 'Juliet', 'Romeo', 'Maisie', 'Josue', 'Cataleya', 'Francisco', 'Danna', 'Bodhi', 'Aubree', 'Cyrus', 'Gabriela', 'Koa', 'Noa', 'Angelo', 'Brooke', 'Aidan', 'Celine', 'Jensen', 'Alessia', 'Erick', 'Hope', 'Hendrix', 'Selah', 'Warren', 'Vanessa', 'Bryan', 'Rory', 'Cody', 'Sydney', 'Leonel', 'Amari', 'Onyx', 'Teagan', 'Ali', 'Adriana', 'Andre', 'Payton', 'Jaziel', 'Rosemary', 'Clayton', 'Laila', 'Saint', 'London', 'Dante', 'Angelina', 'Reid', 'Alayna', 'Casey', 'Kendall', 'Brian', 'Rebecca', 'Gideon', 'Maggie', 'Niko', 'Adelyn', 'Maximus', 'Evelynn', 'Colter', 'Thea', 'Kyler', 'Amina', 'Brady', 'Tessa', 'Zyaire', 'Kayla', 'Cristian', 'Esme', 'Cayden', 'Mckenna', 'Harvey', 'Nicole', 'Cruz', 'Regina', 'Dakota', 'Luciana', 'Damien', 'Julianna', 'Manuel', 'Nayeli', 'Anderson', 'Catherine', 'Cairo', 'Alyssa', 'Colin', 'Journey', 'Joaquin', 'Dream', 'Ezequiel', 'Camilla', 'Karson', 'Ariyah', 'Callan', 'Nina', 'Briggs', 'Joanna', 'Khalil', 'Mya', 'Wade', 'Annabelle', 'Jared', 'Esmeralda', 'Fernando', 'Lauren', 'Ari', 'Fatima', 'Colson', 'Giselle', 'Kylian', 'Harley', 'Archie', 'Jocelyn', 'Banks', 'Phoenix', 'Bowen', 'Trinity', 'Kade', 'Malani', 'Daxton', 'Heidi', 'Jaden', 'Meadow', 'Rhys', 'Raya', 'Sonny', 'Paige', 'Zander', 'Jayla', 'Eduardo', 'Logan', 'Iker', 'Leighton', 'Sullivan', 'Charlee', 'Bradley', 'Viviana', 'Raymond', 'Madilyn', 'Odin', 'Raven', 'Spencer', 'Amora', 'Stephen', 'Navy', 'Prince', 'Itzel', 'Brantley', 'Laura', 'Killian', 'Emory', 'Kamari', 'Azalea', 'Cesar', 'Hayden', 'Dariel', 'Aniyah', 'Eithan', 'Winter', 'Mathias', 'Aurelia', 'Ricardo', 'Alivia', 'Orion', 'Brooklynn', 'Titus', 'Francesca', 'Luciano', 'Serena', 'Rylan', 'Lilliana', 'Pablo', 'Gracelynn', 'Chance', 'Kalani', 'Travis', 'Aisha', 'Kohen', 'Gwendolyn', 'Marco', 'Elaine', 'Jay', 'Nylah', 'Malik', 'Hattie', 'Hector', 'Wynter', 'Edwin', 'Adelynn', 'Armani', 'Adelina', 'Bodie', 'Alessandra', 'Shiloh', 'Mylah', 'Marshall', 'Alayah', 'Remy', 'Anaya', 'Russell', 'Julieta', 'Baylor', 'Rosie', 'Kameron', 'Mariah', 'Tyson', 'Demi', 'Grady', 'Raelyn', 'Oakley', 'Sabrina', 'Baker', 'Helen', 'Winston', 'Everlee', 'Kane', 'Astrid', 'Julius', 'Fiona', 'Desmond', 'Michelle', 'Royal', 'Xiomara', 'Sterling', 'Briella', 'Mario', 'Alexandria', 'Kylo', 'Frances', 'Sergio', 'Sunny', 'Jake', 'Sarai', 'Kashton', 'Alaya', 'Shepherd', 'Melissa', 'Franklin', 'Veronica', 'Ibrahim', 'Mira', 'Ares', 'Zariah', 'Koda', 'Brynn', 'Lawson', 'Reign', 'Hugo', 'Maryam', 'Kyle', 'Lana', 'Kyson', 'Arielle', 'Kobe', 'Raegan', 'Pedro', 'Remington', 'Santino', 'Salem', 'Wilder', 'Elisa', 'Sage', 'Aylin', 'Raiden', 'Emely', 'Damon', 'Carolina', 'Nasir', 'Sylvie', 'Sean', 'Sylvia', 'Forrest', 'Annalise', 'Kian', 'Willa', 'Reed', 'Mallory', 'Tanner', 'Kira', 'Jalen', 'Daniella', 'Apollo', 'Elora', 'Zayne', 'Saige', 'Nehemiah', 'Carmen', 'Edgar', 'Charli', 'Johnny', 'Mckenzie', 'Clark', 'Matilda', 'Eden', 'Miracle', 'Gunner', 'Destiny', 'Isaias', 'Alicia', 'Esteban', 'Elle', 'Hank', 'Colette', 'Alijah', 'Anya', 'Solomon', 'Madeleine', 'Wells', 'Oaklee', 'Sutton', 'Skye', 'Royce', 'Cali', 'Callen', 'Daleyza', 'Reece', 'Alexis', 'Gianni', 'Holly', 'Noel', 'Katalina', 'Quinn', 'Miley', 'Raphael', 'Alanna', 'Corbin', 'Felicity', 'Erik', 'Joy', 'Tripp', 'Helena', 'Atreus', 'Makayla', 'Francis', 'Amirah', 'Kayce', 'Maia', 'Callahan', 'Armani', 'Devin', 'Alma', 'Troy', 'Anahi', 'Sylas', 'Ari', 'Fabian', 'Bianca', 'Zaire', 'Scarlet', 'Donovan', 'Amiyah', 'Johnathan', 'Dorothy', 'Frank', 'Stephanie', 'Lewis', 'Fernanda', 'Moshe', 'Briana', 'Adan', 'Alison', 'Alexis', 'Lorelai', 'Tadeo', 'Renata', 'Ronin', 'Macie', 'Marcos', 'Makenna', 'Kieran', 'Imani', 'Leonidas', 'Jimena', 'Bo', 'Kate', 'Kendrick', 'Liana', 'Ruben', 'Cameron', 'Camilo', 'Lyra', 'Garrett', 'Maddison', 'Matthias', 'Izabella', 'Emanuel', 'Amanda', 'Jeffrey', 'Lorelei', 'Collin', 'Dayana', 'Lucian', 'Gracelyn', 'Augustus', 'Opal', 'Memphis', 'Nadia', 'Rowen', 'Brinley', 'Yusuf', 'Madelynn', 'Finnegan', 'Calliope', 'Makai', 'Paris', 'Lionel', 'Camryn', 'Caiden', 'Danielle', 'Rodrigo', 'Cassidy', 'Uriel', 'Cecelia', 'Lucca', 'Haisley', 'Philip', 'Jordan', 'Andy', 'Faye', 'Kaison', 'Marlee', 'Jaiden', 'Bonnie', 'Porter', 'Allie', 'Jasiah', 'Edith', 'Ridge', 'Emmy', 'Frederick', 'Mae', 'Amiri', 'Kaliyah', 'Rocco', 'Oakleigh', 'Asa', 'Meredith', 'Ayaan', 'Carter', 'Kason', 'Kamryn', 'Denver', 'Ariah', 'Dalton', 'Maxine', 'Major', 'Heaven', 'Valentino', 'April', 'Allen', 'Blaire', 'Kolton', 'Jennifer', 'Zaiden', 'Leona', 'Ariel', 'Murphy', 'Rome', 'Ivory', 'Ford', 'Florence', 'Leland', 'Lexi', 'Marcelo', 'Angel', 'Seth', 'Alondra', 'Jamir', 'Hanna', 'Leandro', 'Rhea', 'Miller', 'Bristol', 'Roberto', 'Amalia', 'Alessandro', 'Katie', 'Gregory', 'Monroe', 'Hezekiah', 'Emelia', 'Jonas', 'Maliyah', 'Cassian', 'Kora', 'Deacon', 'Ariya', 'Jaxton', 'Mariam', 'Keanu', 'Lyric', 'Alonzo', 'Makenzie', 'Moises', 'Frankie', 'Conrad', 'Jacqueline', 'Drew', 'Jazlyn', 'Bruce', 'Legacy', 'Mohamed', 'Margo', 'Anakin', 'Clementine', 'Soren', 'Maren', 'Mack', 'Paislee', 'Pierce', 'Alejandra', 'Kylan', 'Sevyn', 'Princeton', 'Jolene', 'Zain', 'Averie', 'Trevor', 'Briar', 'Morgan', 'Yaretzi', 'Ozzy', 'Gabrielle', 'Roy', 'Jessica', 'Dominick', 'Rylie', 'Shane', 'Alia', 'Hamza', 'Zahra', 'Moses', 'Emerie', 'Dax', 'Lilian', 'Lawrence', 'Arleth', 'Ander', 'Virginia', 'Ledger', 'Avianna', 'Enrique', 'Royalty', 'Rayan', 'Azariah', 'Johan', 'Kenzie', 'Saul', 'Kyla', 'Jamari', 'Sierra', 'Armando', 'Halo', 'Kaysen', 'Holland', 'Samson', 'Reyna', 'Azariah', 'Thalia', 'Maximilian', 'Keira', 'Rio', 'Capri', 'Braylen', 'Marina', 'Julio', 'Noemi', 'Mohammad', 'Amber', 'Cassius', 'Miranda', 'Kasen', 'Sariyah', 'Maximo', 'Rosalia', 'Omari', 'Indie', 'Clay', 'Oaklyn', 'Izaiah', 'Anne', 'Lian', 'Mara', 'Emir', 'Lina', 'Jaime', 'Wrenlee', 'Samir', 'Mina', 'Gerardo', 'Louise', 'Kaizen', 'Beatrice', 'Zachariah', 'Jovie', 'Jayson', 'Ivanna', 'Albert', 'Nalani', 'Taylor', 'Journi', 'Sincere', 'Marceline', 'Cillian', 'Ailani', 'Gunnar', 'Myra', 'Boone', 'Mavis', 'Raul', 'Aliana', 'Jamie', 'Kinley', 'Jayceon', 'Ainsley', 'Scott', 'Jaylani', 'Westin', 'Eve', 'Danny', 'Iyla', 'Arjun', 'Leyla', 'Kamden', 'Alexa', 'Colby', 'Arlet', 'Peyton', 'Lylah', 'Koen', 'Charleigh', 'Nikolai', 'Chaya', 'Dorian', 'Cleo', 'Ocean', 'Tiana', 'Louie', 'Estella', 'Layton', 'Nellie', 'Ronald', 'Winnie', 'Jase', 'Yara', 'Kyro', 'Mikayla', 'Benson', 'Dallas', 'Davis', 'Sasha', 'Huxley', 'Scottie', 'Kenzo', 'Hadassah', 'Conor', 'Amani', 'Mohammed', 'Ila', 'Arturo', 'Kaitlyn', 'Phillip', 'Ellianna', 'Augustine', 'Abby', 'Reign', 'Skyler', 'Yosef', 'Amaia', 'Kareem', 'Freyja', 'Keegan', 'Romina', 'Vicente', 'Lennox', 'Salem', 'Jenna', 'Reese', 'Kennedi', 'Fletcher', 'Kayleigh', 'Shawn', 'Melany', 'Braylon', 'Amoura', 'Alden', 'Mckinley', 'Julien', 'Angelica', 'Cannon', 'Keilani', 'Chaim', 'Michaela', 'Gustavo', 'Zariyah', 'Boston', 'Cassandra', 'Zeke', 'Noah', 'Eliam', 'Remy', 'Corey', 'Nia', 'Dennis', 'Reina', 'Madden', 'Milan', 'Marvin', 'Jazmin', 'Elio', 'Davina', 'Krew', 'Della', 'Ahmed', 'Dylan', 'Layne', 'Marie', 'Nikolas', 'Galilea', 'Mac', 'Violeta', 'Otis', 'Jaliyah', 'Harlan', 'Jenesis', 'Azriel', 'Melina', 'Emmitt', 'Isabela', 'Brixton', 'Priscilla', 'Donald', 'Emberly', 'Musa', 'Erin', 'Amos', 'Aliza', 'Jamison', 'Eileen', 'Dario', 'Shelby', 'Roland', 'Kelsey', 'Zakai', 'Laney', 'Aarav', 'Siena', 'Caspian', 'Braelynn', 'Finnley', 'Analia', 'Raylan', 'Elliott', 'Mauricio', 'Rosa', 'Briar', 'Aleena', 'Wilson', 'Leslie', 'Chosen', 'Gloria', 'Sam', 'Kataleya', 'Tru', 'Martha', 'Trace', 'Irene', 'Waylen', 'Clover', 'Quincy', 'Penny', 'Santana', 'Ryan', 'Creed', 'Kaeli', 'Jakari', 'Taytum', 'Westley', 'Karsyn', 'Amias', 'Kathryn', 'Azrael', 'Estrella', 'Drake', 'Adrianna', 'Duke', 'Flora', 'Ahmad', 'Goldie', 'Axton', 'Halle', 'Chandler', 'Haley', 'Hassan', 'Sloan', 'Houston', 'Fallon', 'Tommy', 'Macy', 'Eliseo', 'Vienna', 'Dustin', 'Janelle', 'Leonard', 'Elowyn', 'Kyree', 'Megan', 'Truett', 'Azari', 'Abdiel', 'Maci', 'Azael', 'Aya', 'Ezrah', 'Kyra', 'Zamir', 'Lillie', 'Dexter', 'Milena', 'Salvador', 'Birdie', 'Uriah', 'Liv', 'Ryland', 'Christina', 'Zyair', 'Novah', 'Karim', 'Zelda', 'Lee', 'Paula', 'Rhodes', 'Julie', 'Bruno', 'Selene', 'Case', 'Khaleesi', 'Mylo', 'Chelsea', 'Valentin', 'Estelle', 'Abram', 'Karla', 'Avyaan', 'Chana', 'Cal', 'Marigold', 'Keith', 'Laurel', 'Alvaro', 'Promise', 'Enoch', 'Rayna', 'Trey', 'Alisson', 'Clyde', 'Bethany', 'Nathanael', 'Jemma', 'Khai', 'Yareli', 'Rex', 'Adalee', 'Zaid', 'Andi', 'Dutton', 'Coraline', 'Skyler', 'Hana', 'Tomas', 'Kiana', 'Wylder', 'Madilynn', 'Darius', 'Monica', 'Crue', 'Charley', 'Jakai', 'Dior', 'Zayd', 'Arlette', 'Gage', 'Lara', 'Riggs', 'Whitley', 'Wayne', 'Love', 'Jiraiya', 'Zaniyah', 'Junior', 'Inaya', 'Aryan', 'Angie', 'Carmelo', 'Elodie', 'Conner', 'Nola', 'Alberto', 'Rivka', 'Alfredo', 'Kendra', 'Loyal', 'Marilyn', 'Douglas', 'Aleah', 'Vincenzo', 'Emerald', 'Aron', 'Persephone', 'Casen', 'Addilyn', 'Forest', 'Amayah', 'Avi', 'Bridget', 'Bellamy', 'Giana', 'Emery', 'Johanna', 'Bridger', 'Kenna', 'Brock', 'Milana', 'Misael', 'Baylor', 'Lennon', 'Brynleigh', 'Zahir', 'Kensley', 'Boden', 'Zaria', 'Derrick', 'Ellis', 'Dilan', 'Aviana', 'Roger', 'Lacey', 'Marcel', 'Leilany', 'Rayden', 'Drew', 'Jefferson', 'Ezra', 'Alvin', 'Lenora', 'Kaiser', 'Loretta', 'Blaze', 'Adley', 'Dillon', 'Novalee', 'Magnus', 'Aila', 'Quentin', 'Karina', 'Ray', 'Adhara', 'Dakari', 'Georgina', 'Lachlan', 'Emmie', 'Ty', 'Theodora', 'Abdullah', 'Kelly', 'Chris', 'Kylee', 'Orlando', 'Lottie', 'Yael', 'Malaysia', 'Gian', 'Paulina', 'Benicio', 'Lakelynn', 'Franco', 'Dani', 'Evander', 'Denver', 'Flynn', 'Dulce', 'Harry', 'Jamie', 'Robin', 'Sky', 'Sevyn', 'Carly', 'Hugh', 'Kinslee', 'Aries', 'Marisol', 'Cason', 'Henley', 'Idris', 'Jayleen', 'Ambrose', 'Jream', 'Issac', 'Cheyenne', 'Yehuda', 'Maisy', 'Brycen', 'Noor', 'Cayson', 'Robin', 'Rey', 'Savanna', 'Santos', 'Ramona', 'Ben', 'Aileen', 'Nelson', 'Kaiya', 'Wes', 'Emberlynn', 'Westyn', 'Jessie', 'Khaza', 'Zayla', 'Bjorn', 'Lea', 'Kiaan', 'Samira', 'Seven', 'Araceli', 'Watson', 'Azaria', 'Gatlin', 'Pearl', 'Izael', 'Elyse', 'Stanley', 'Hunter', 'Allan', 'Kori', 'Jahmir', 'Louisa', 'Landen', 'Kamari', 'Neil', 'Nyomi', 'Quinton', 'Skyla', 'Chozen', 'Treasure', 'Noe', 'Alexia', 'Reuben', 'Gwen', 'Damir', 'Alena', 'Bear', 'Tallulah', 'Jimmy', 'Veda', 'Kannon', 'Mikaela', 'Lance', 'Kya', 'Melvin', 'Scout', 'Remi', 'Valery', 'Yousef', 'Adele', 'Lochlan', 'Livia', 'Arian', 'Naya', 'Kenji', 'Ocean', 'Khari', 'Iliana', 'Rohan', 'Bellamy', 'Legacy', 'Celia', 'Edison', 'Vada', 'Emory', 'Zaylee', 'Rudy', 'Ashlyn', 'Eliel', 'Mercy', 'Aden', 'Zendaya', 'Byron', 'Berkley', 'Dereck', 'Marlowe', 'Everest', 'Arely', 'Yahir', 'Aspyn', 'Guillermo', 'Maddie', 'Alec', 'Avani', 'Brodie', 'Belen', 'Massimo', 'Linda', 'Mitchell', 'Luz', 'Anders', 'Teresa', 'Alonso', 'Meilani', 'Jaxxon', 'Nala', 'Tony', 'Malaya', 'Jireh', 'Amiri', 'Kingsley', 'Anais', 'Jerry', 'Lisa', 'Ayan', 'Ivey', 'Brayan', 'Katelyn', 'Ramon', 'Dania', 'Jagger', 'Zoya', 'Elisha', 'Ailany', 'Vihaan', 'Artemis', 'Teo', 'Rayne', 'Eddie', 'Brittany', 'Judson', 'Cielo', 'Leif', 'Janiyah', 'Trenton', 'Kallie', 'Grey', 'Yasmin', 'Joziah', 'Zora', 'Felipe', 'Aliya', 'Jesiah', 'Billie', 'Zyon', 'Elia', 'Kyaire', 'Khalani', 'Ernesto', 'Rosalina', 'Ishaan', 'Zhuri', 'Matheo', 'Ainara', 'Ricky', 'Alitzel', 'Fisher', 'Stormi', 'Keaton', 'Cynthia', 'Kylen', 'Elina', 'Marcellus', 'Lilianna', 'Izan', 'Zainab', 'Leroy', 'Barbara', 'Jedidiah', 'Ensley', 'Ignacio', 'Miller', 'Ira', 'Waverly', 'Zev', 'Winona', 'Mustafa', 'Jaycee', 'Yahya', 'Andie', 'Aurelio', 'Kimber', 'Brendan', 'Marianna', 'Calum', 'Keyla', 'Jericho', 'Baylee', 'Nixon', 'Emryn', 'Demetrius', 'Giuliana', 'Eiden', 'Karter', 'Rocky', 'Liberty', 'Langston', 'Sol', 'Jovanni', 'Amelie', 'Mathew', 'Hadlee', 'Landyn', 'Harmoni', 'Murphy', 'Tiffany', 'Axl', 'Chandler', 'Dane', 'Elliot', 'Jrue', 'Lilyana', 'Justice', 'Nori', 'Kellan', 'Salma', 'Semaj', 'Dalia', 'Thaddeus', 'Judith', 'Curtis', 'Madalyn', 'Dash', 'Raquel', 'Zavier', 'Jolie', 'Devon', 'Keily', 'Joe', 'Magdalena', 'Joey', 'Yamileth', 'Jon', 'Bria', 'Harlem', 'Amaris', 'Jairo', 'Harlee', 'Ryatt', 'August', 'Salvatore', 'Ayleen', 'Van', 'Kimora', 'Zechariah', 'Braelyn', 'Coleson', 'Kamiyah', 'Eugene', 'Indy', 'Kellen', 'Princess', 'Alistair', 'Ruthie', 'Colten', 'Ashlynn', 'Jabari', 'Jazmine', 'Lucien', 'Laylani', 'Castiel', 'Marleigh', 'Cain', 'Raina', 'Harold', 'Roselyn', 'Alfred', 'Simone', 'Benedict', 'Anika', 'Shmuel', 'Lakelyn', 'Duncan', 'Luella', 'Ermias', 'Nataly', 'Yadiel', 'Giovanna', 'Imran', 'Greta', 'Kaisen', 'Solana', 'Zen', 'Bailee', 'Eren', 'Joelle', 'Kolson', 'Kara', 'Kye', 'Etta', 'Jasiel', 'Julissa', 'Kyren', 'Kai', 'Marlon', 'Avayah', 'Palmer', 'Nancy', 'Adler', 'Alianna', 'Aldo', 'Ayra', 'Meir', 'Sarahi', 'Osiris', 'Eleanora', 'Ameer', 'Kenia', 'Kartier', 'Emmeline', 'Wesson', 'Luisa', 'Ahmir', 'Xyla', 'Mordechai', 'Cadence', 'Nova', 'Reya', 'Randy', 'Blessing', 'Shepard', 'Elouise', 'Talon', 'Emiliana', 'Vance', 'Annika', 'Asaiah', 'Lilia', 'Boaz', 'Mazie', 'Kenai', 'Saoirse', 'Jones', 'Aura', 'Carl', 'Aleyna', 'Stefan', 'Kassidy', 'Deandre', 'Carla', 'Kelvin', 'Indigo', 'Leighton', 'Saanvi', 'Yaakov', 'Tru', 'Foster', 'Winifred', 'Rishi', 'Layne', 'Yisroel', 'Malayah', 'Darwin', 'Dana', 'Neo', 'Deborah', 'Titan', 'Hayley', 'Maurice', 'Sapphire', 'Mccoy', 'Seraphina', 'Alfonso', 'Kahlani', 'Henrik', 'Nyra', 'Jeremias', 'Quincy', 'Kole', 'Soleil', 'Mael', 'Allyson', 'True', 'Paloma', 'Veer', 'Whitney', 'Jadiel', 'Laylah', 'Karsyn', 'Violette', 'Mekhi', 'Kairi', 'Atharv', 'Leanna', 'Darren', 'Natasha', 'Eliezer', 'Ainhoa', 'Gordon', 'Alaiya', 'Mikael', 'Esperanza', 'Stone', 'Amyra', 'Wren', 'Clare', 'Ephraim', 'Neriah', 'Osman', 'Araya', 'Ulises', 'Aadhya', 'Kody', 'Elisabeth', 'Thatcher', 'Sariah', 'Abner', 'Shay', 'Cullen', 'Angelique', 'Damari', 'Ayah', 'Hollis', 'Aylani']
    wanderStrength = 0.1
    pheraWeakness = 60
    pheraAngle = 100

    def __init__(self, coord, WORLDSIZE):
        self.coolName = random.choice(Ant.nameList)
        self.color = 'black'
        self.rect = Rect(coord[0],coord[1],15,7)
        self.food = None
        self.speed = 5
        #direction is the coeficcient of pi to create the radians
        self.direction = pgmath.Vector2((random.random()-0.5)*2,(random.random()-0.5)*2)
        self.WORLDSIZE = WORLDSIZE #tuple (width, height)
        self.sightBox = Rect(coord[0],coord[1],100,100)
        self.inSightList = []


    def move(self):
        self.sight_attraction()
        self.rand_direction()
        self.rect.centerx += self.speed * self.direction.x
        self.rect.centery += self.speed * self.direction.y
        self.sightBox.centerx = self.rect.centerx
        self.sightBox.centery = self.rect.centery
        if str(self.food) == 'Food':
            self.food.move()

    def rand_direction(self):

        self.direction.x += (random.random()-0.5) * Ant.wanderStrength
        self.direction.y += (random.random()-0.5) * Ant.wanderStrength
        avoidX = (((self.rect.centerx - (self.WORLDSIZE[0]//2)) / (self.WORLDSIZE[0]//2))**11)*-1
        avoidY = (((self.rect.centery - (self.WORLDSIZE[1]//2)) / (self.WORLDSIZE[1]//2))**11)*-1
        avoidWallMag = math.sqrt(avoidY**2 + avoidX**2)
        self.direction.x += avoidX * avoidWallMag
        self.direction.y += avoidY * avoidWallMag
        self.direction = self.direction.normalize()



    def sight_attraction(self):
        for i in self.inSightList:
            objDis = pgmath.Vector2(i.rect.x - self.rect.centerx, i.rect.y - self.rect.centery)
            angle = self.in_view(objDis)
            if type(angle) is float:
                if str(i) == 'Phera' and abs(angle) < Ant.pheraAngle and objDis.length() > 5:
                    try:
                        pheraType = (i.color[0] - i.color[2]) / abs(i.color[0] - i.color[2]) #Red is + Blue is -
                    except ZeroDivisionError as e:
                        print(f"DEBUG: i.r:{i.color[0]} i.g:{i.color[1]} i.b:{i.color[2]}  i.strength{i.strength}")
                        raise ZeroDivisionError

                    if self.food and pheraType < 0:
                        self.direction.rotate_ip(angle * i.strength / Ant.pheraWeakness)
                    elif not self.food and pheraType > 0:
                        self.direction.rotate_ip(angle * i.strength / Ant.pheraWeakness)
                elif str(i) == 'Nest' and str(self.food) == 'Food':
                    self.direction.rotate_ip(angle)
                elif str(i) == 'Food' and str(self.food) != 'Food':
                    self.direction.rotate_ip(angle)

        #clears inSightObjects
        self.inSightList = []
        self.direction.normalize_ip()


    def in_view(self, objDis):
            if objDis.length() != 0:
                objDis.normalize()
                angle = self.direction.angle_to(objDis)
                if 360 - abs(angle) < 120:
                    return 360 - (angle * (angle/abs(angle)))
                elif abs(angle) <= 120:
                    return angle
                else:
                    return False
            else:
                return False



    def __str__(self):
        return 'Ant'


    def create_pheramone(self):
        if str(self.food) == 'Food':
            col = (255,0,0)
        else:
            col = (0,0,255)
        return Pheramone(self.rect.x, self.rect.y, col)



class Pheramone:
    fadeRate = 0.2
    def __init__(self, x, y, color):
        self.rect = Rect(x, y, 5, 5)
        self.color = color
        self.strength = 1.0

    def fade(self):
        self.strength -= Pheramone.fadeRate / 60
        if self.strength < 0:
            del self
        else:
            newLis = []
            for i in self.color:
                if i < 255:
                    newVal = int(255 * (1 - self.strength))
                    if newVal == 255:
                        print("ROUGE COLOR")
                        print(f"1-self.strength = {(1 - self.strength)}")
                        print(f"anw * 220 = {255 * (1 - self.strength)}")
                    newLis.append(newVal)
                else:
                    newLis.append(255)
            self.color = tuple(newLis)

    def __str__(self):
        return 'Phera'




