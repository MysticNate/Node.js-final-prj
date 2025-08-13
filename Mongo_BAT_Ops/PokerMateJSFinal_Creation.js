// Creating the DB Scrip \\

// First we will use our DB "PokerMateJSFinal" (either creating / using)
db = db.getSiblingDB("PokerMateJSFinal");
// Then dropping it
db.dropDatabase();
// Then we will create it from scratch
db = db.getSiblingDB("PokerMateJSFinal");

// // Important note:
// // We opted not to use random data, as we have real data we wanted to build the DB onabort
// // However to show that we are capable of creating random data we've added a random function here

// function generateRandomUsers(numUsers, favPlayersPerUser) {
//   const userNames = ["JustOneChip", "PokerFace", "CardShark", "AllInAce", "TheGrinder", "StackMaster"];
//   const playerNames = ["Ron", "Lerner", "Vexy", "Pardo", "Gat", "Eilon", "Idan", "Ori", "Yovel", "Dor", "Yonatan", "Hadar"];
//   const groups = ["Kfar-Yona OG's", "Ruppin Friends", "Hood Legends", "Downtown Aces"];

//   const users = [];

//   // Runtill you make numUsers that was sent to the function
//   for (let i = 0; i < numUsers; i++) {
//     const username = userNames[i % userNames.length] + "_" + Math.floor(Math.random() * 1000);
//     const userID = `App_User_${i + 1}`;
//     const email = `${username.toLowerCase()}@gmail.com`;

//     // Generate favPlayers
//     const favPlayers = [];
//     const usedPlayerNames = new Set();

//     while (favPlayers.length < favPlayersPerUser && usedPlayerNames.size < playerNames.length) {
//       const randomIndex = Math.floor(Math.random() * playerNames.length);
//       const playerName = playerNames[randomIndex];
//       if (usedPlayerNames.has(playerName)) continue;
//       usedPlayerNames.add(playerName);

//       favPlayers.push({
//         playerName,
//         phone: `054-${100 + i}${randomIndex}-${1000 + randomIndex}`,
//         email: `${playerName.toLowerCase()}@gmail.com`,
//         group: groups[randomIndex % groups.length],
//         created: new Date(),
//         updated: new Date(),
//         profitLoss: Math.floor(Math.random() * 2000 - 1000), // between -1000 and +1000
//       });
//     }

//     // Add user object
//     users.push({
//       _id: userID,
//       email,
// IMPORTANT: Because we were ordered to only use TXT based files we cannot introduce external libraries or modules for secure password hashing (bcrypt), so the password is "password" for all users
//       hash_password: "$2a$12$q72BPdnkCU8bi55u8k41quPyZ201nYTcTfYnFwP92ZZ2u3U3aSmd2",
//       created_at: new Date(),
//       username,
//       isAdmin: i === 0,
//       isDeleted: false,
// 	  // Create all random stats for userStatistics
//       userStatistics: {
//         gamesRecorded: Math.floor(Math.random() * 10),
//         problemsSolved: Math.floor(Math.random() * 5),
//         winningStreak: Math.floor(Math.random() * 10),
//         maxProfitPersonal: Math.floor(Math.random() * 1000),
//         maxProfitGameID: Math.floor(Math.random() * 10),
//         maxChipsOnTable: Math.floor(Math.random() * 5000),
//         maxChipsOnTableGameID: Math.floor(Math.random() * 10),
//         maxLossAll: Math.floor(Math.random() * -1000),
//         maxProfitAll: Math.floor(Math.random() * 1000),
//         maxLossAllName: playerNames[Math.floor(Math.random() * playerNames.length)],
//         maxProfitAllName: playerNames[Math.floor(Math.random() * playerNames.length)],
//         maxLossAllGameID: Math.floor(Math.random() * 10),
//         maxProfitAllGameID: Math.floor(Math.random() * 10),
//       },
//       favPlayers,
//     });
//   }

//   return users;
// }

// // Example usage:
// let randomUsers = generateRandomUsers(3, 4); // 3 users, each with 4 favPlayers saved to randomUsers

// print(randomUsers); // Print all of the users created
// db.Users.insertMany(randomUsers); // To insert

// -------------------------------------------------------------------------------------------

// We will create all of the 3 collection our DB is going to use
db.createCollection("Global");
db.createCollection("Users");
db.createCollection("Games");

// For each collection we are going to have 3-9 documents (other than Global which will be 1 document only)
// Users data insert (insertMany) \\
db.Users.insertMany([
  {
    _id: "App_User_1",
    email: "giora@gmail.com",
    hash_password:
      "$2a$12$0hXR/TSdx8h12r3fCvCKuupCznvKXg3XlQ95HkjHGQbWmnZW7MkZe",
    created_at: new Date("2021-01-01T04:20:00+03:00"),
    username: "JustOneChip",
    role: "admin",
    isDeleted: false,
    userStatistics: {
      gamesRecorded: 3,
      problemsSolved: 1,
      winningStreak: 3,
      maxProfitPersonal: 557,
      maxProfitGameID: 3,
      maxChipsOnTable: 3600,
      maxChipsOnTableGameID: 1,
      maxLossAll: -947,
      maxProfitAll: 1344,
      maxLossAllName: "Pardo",
      maxProfitAllName: "Eilon",
      maxLossAllGameID: 1,
      maxProfitAllGameID: 1,
    },
    favPlayers: [
      {
        playerName: "Ron",
        phone: "054-123-1234",
        email: "ron@gmail.com",
        group: "Kfar-Yona OG's",
        created: new Date("2021-01-01T04:25:01+03:00"),
        updated: new Date("2023-04-30T05:06:00+03:00"),
        profitLoss: -268,
      },
      {
        playerName: "Lerner",
        phone: "054-123-1235",
        email: "leri@gmail.com",
        group: "Ruppin Friends",
        created: new Date("2021-01-01T04:25:02+03:00"),
        updated: new Date("2023-05-31T02:32:00+03:00"),
        profitLoss: 152,
      },
      {
        playerName: "Vexy",
        phone: "054-123-1236",
        email: "vexi@gmail.com",
        group: "Kfar-Yona OG's",
        created: new Date("2021-01-01T04:25:03+03:00"),
        updated: new Date("2023-05-31T02:32:00+03:00"),
        profitLoss: -976,
      },
      {
        playerName: "Pardo",
        phone: "054-123-1237",
        email: "pardo@gmail.com",
        group: "Kfar-Yona OG's",
        created: new Date("2021-01-01T04:25:04+03:00"),
        updated: new Date("2023-04-30T05:06:00+03:00"),
        profitLoss: -947,
      },
    ],
  },
  {
    _id: "App_User_2",
    email: "nati@gmail.com",
    hash_password:
      "$2a$12$ZsTGRDf9958r9B7NUBOF7.B21lxp9llC/u/S8XqqcIaioHMi/Ha2e",
    created_at: new Date("2021-01-01T04:21:00+03:00"),
    username: "NatiTheKing",
    role: "user",
    isDeleted: false,
    userStatistics: {
      gamesRecorded: 3,
      problemsSolved: 3,
      winningStreak: 2,
      maxLossPersonal: -1000,
      maxProfitPersonal: 159.5,
      maxLossGameID: 1,
      maxProfitGameID: 2,
      maxChipsOnTable: 6150,
      maxChipsOnTableGameID: 1,
      maxLossAll: -2200,
      maxProfitAll: 1345,
      maxLossAllName: "Shay",
      maxProfitAllName: "David",
      maxLossAllGameID: 1,
      maxProfitAllGameID: 1,
    },
    favPlayers: [
      {
        playerName: "David",
        phone: "054-456-7890",
        email: "david@gmail.com",
        group: "Usual Suspects",
        created: new Date("2021-01-01T04:30:01+03:00"),
        updated: new Date("2025-02-02T06:46:00+03:00"),
        profitLoss: 1345,
      },
      {
        playerName: "Dor",
        phone: "054-456-7891",
        email: "dor@gmail.com",
        group: "Usual Suspects",
        created: new Date("2021-01-01T04:30:02+03:00"),
        updated: new Date("2025-03-29T03:58:00+03:00"),
        profitLoss: -319,
      },
      {
        playerName: "Shay",
        phone: "054-456-7892",
        email: "shay@gmail.com",
        group: "Usual Suspects",
        created: new Date("2021-01-01T04:30:03+03:00"),
        updated: new Date("2025-03-29T03:58:00+03:00"),
        profitLoss: -2750,
      },
    ],
  },
  {
    _id: "App_User_3",
    email: "mor@gmail.com",
    hash_password:
      "$2a$12$mKtxKRjATQRyeFlnP3AZmOrS8eothO7UB1rKou9Wcgj3iRYEUzvBC",
    created_at: new Date("2021-01-01T04:22:00+03:00"),
    username: "MorIsMore",
    role: "user",
    isDeleted: false,
    userStatistics: {
      gamesRecorded: 3,
      problemsSolved: 0,
      winningStreak: 0,
      maxLossPersonal: -256.25,
      maxProfitPersonal: 469,
      maxLossGameID: 3,
      maxProfitGameID: 2,
      maxChipsOnTable: 800,
      maxChipsOnTableGameID: 1,
      maxLossAll: -256.25,
      maxProfitAll: 469,
      maxLossAllName: "MorIsMore",
      maxProfitAllName: "MorIsMore",
      maxLossAllGameID: 3,
      maxProfitAllGameID: 2,
    },
    favPlayers: [
      {
        playerName: "George",
        phone: "054-555-9876",
        email: "george@gmail.com",
        group: "My Friends",
        created: new Date("2021-01-01T04:35:01+03:00"),
        updated: new Date("2024-09-28T21:50:00+03:00"),
        profitLoss: 5.25,
      },
      {
        playerName: "Stav",
        phone: "054-555-9875",
        email: "stav@gmail.com",
        group: "My Friends",
        created: new Date("2021-01-01T04:35:02+03:00"),
        updated: new Date("2024-09-12T03:58:00+03:00"),
        profitLoss: 31,
      },
      {
        playerName: "Sarah",
        phone: "054-555-9874",
        email: "sarah@gmail.com",
        group: "Bar Guys",
        created: new Date("2021-01-01T04:35:03+03:00"),
        updated: new Date("2024-09-28T21:50:00+03:00"),
        profitLoss: 258,
      },
    ],
  },
]);

// Games data insert (insertMany) \\
db.Games.insertMany([
  {
    _id: "App_Game_1",
    userID: "App_User_1",
    userGameID: 1,
    type: "Mixed",
    programRunTime: new Date("2023-04-30T05:06:00+03:00"),
    location: "Pardo's Place",
    resolved: true,
    resolvedString:
      "Missing chips (3₪) - Losers Gain Error - Total cash-out is less than total buy-in - Losers gain unclaimed chips - The biggest loser 'Pardo' gets all of the extra chips to his cashout (3₪)",
    gameString:
      "Eilon 100 1444 , Idan 150 942 , JustOneChip 350 539 , Ori 800 590 , Ron 350 82 , Liron 300 0 , Vexy 600 0 , Pardo 950 0",
    gameUserNote: "Pardo is showing a serious lack of poker skills...",
    totalCashOnTable: 3600,
    gamePlayers: [
      {
        playerName: "Eilon",
        buyIn: 100,
        cashOut: 1444,
        profitLoss: 1344,
      },
      {
        playerName: "Idan",
        buyIn: 150,
        cashOut: 942,
        profitLoss: 792,
      },
      {
        playerName: "JustOneChip",
        buyIn: 350,
        cashOut: 539,
        profitLoss: 189,
      },
      {
        playerName: "Ori",
        buyIn: 800,
        cashOut: 590,
        profitLoss: -210,
      },
      {
        playerName: "Ron",
        buyIn: 350,
        cashOut: 82,
        profitLoss: -268,
      },
      {
        playerName: "Liron",
        buyIn: 300,
        cashOut: 0,
        profitLoss: -300,
      },
      {
        playerName: "Vexy",
        buyIn: 600,
        cashOut: 0,
        profitLoss: -600,
      },
      {
        playerName: "Pardo",
        buyIn: 950,
        cashOut: 3,
        profitLoss: -947,
      },
    ],
    gameDebts: [
      {
        debtor: "Pardo",
        creditor: "JustOneChip",
        amount: 189,
        paymentType: "BIT",
      },
      {
        debtor: "Pardo",
        creditor: "Eilon",
        amount: 758,
        paymentType: "BIT",
      },
      {
        debtor: "Vexy",
        creditor: "Eilon",
        amount: 568,
        paymentType: "BIT",
      },
      {
        debtor: "Vexy",
        creditor: "Idan",
        amount: 14,
        paymentType: "BIT",
      },
      {
        debtor: "Liron",
        creditor: "Idan",
        amount: 300,
        paymentType: "Cash",
      },
      {
        debtor: "Ron",
        creditor: "Idan",
        amount: 268,
        paymentType: "BIT",
      },
      {
        debtor: "Ori",
        creditor: "Idan",
        amount: 210,
        paymentType: "Cash",
      },
    ],
  },
  {
    _id: "App_Game_2",
    userID: "App_User_1",
    userGameID: 2,
    type: "Mixed",
    programRunTime: new Date("2023-05-17T03:27:00+03:00"),
    location: "My Home",
    resolved: false,
    gameString:
      "Vexy 150 485 , JustOneChip 50 381 , Lerner 50 180 , Gat 500 254 , Yovel 550 0",
    gameUserNote: "New guy Yovel was chill, should invite him again.",
    totalCashOnTable: 1300,
    gamePlayers: [
      {
        playerName: "Vexy",
        buyIn: 150,
        cashOut: 485,
        profitLoss: 335,
      },
      {
        playerName: "JustOneChip",
        buyIn: 50,
        cashOut: 381,
        profitLoss: 331,
      },
      {
        playerName: "Lerner",
        buyIn: 50,
        cashOut: 180,
        profitLoss: 130,
      },
      {
        playerName: "Gat",
        buyIn: 500,
        cashOut: 254,
        profitLoss: -246,
      },
      {
        playerName: "Yovel",
        buyIn: 550,
        cashOut: 0,
        profitLoss: -550,
      },
    ],
    gameDebts: [
      {
        debtor: "Yovel",
        creditor: "Vexy",
        amount: 335,
        paymentType: "BIT",
      },
      {
        debtor: "Yovel",
        creditor: "JustOneChip",
        amount: 215,
        paymentType: "Cash",
      },
      {
        debtor: "Gat",
        creditor: "JustOneChip",
        amount: 116,
        paymentType: "BIT",
      },
      {
        debtor: "Gat",
        creditor: "Lerner",
        amount: 130,
        paymentType: "BIT",
      },
    ],
  },
  {
    _id: "App_Game_3",
    userID: "App_User_1",
    userGameID: 3,
    type: "Mixed",
    programRunTime: new Date("2023-05-31T02:32:00+03:00"),
    location: "My Home",
    resolved: false,
    gameString:
      "JustOneChip 1050 1607 , Gat 300 846 , Lerner 150 172 , Dor 100 0 , Yonatan 360 231 , Hadar 400 215 , Vexy 950 239",
    gameUserNote: "It was a nice game a lot of good pots!",
    totalCashOnTable: 3310,
    gamePlayers: [
      {
        playerName: "JustOneChip",
        buyIn: 1050,
        cashOut: 1607,
        profitLoss: 557,
      },
      {
        playerName: "Gat",
        buyIn: 300,
        cashOut: 846,
        profitLoss: 546,
      },
      {
        playerName: "Lerner",
        buyIn: 150,
        cashOut: 172,
        profitLoss: 22,
      },
      {
        playerName: "Dor",
        buyIn: 100,
        cashOut: 0,
        profitLoss: -100,
      },
      {
        playerName: "Yonatan",
        buyIn: 360,
        cashOut: 231,
        profitLoss: -129,
      },
      {
        playerName: "Hadar",
        buyIn: 400,
        cashOut: 215,
        profitLoss: -185,
      },
      {
        playerName: "Vexy",
        buyIn: 950,
        cashOut: 239,
        profitLoss: -711,
      },
    ],
    gameDebts: [
      {
        debtor: "Vexy",
        creditor: "JustOneChip",
        amount: 557,
        paymentType: "BIT",
      },
      {
        debtor: "Vexy",
        creditor: "Gat",
        amount: 154,
        paymentType: "BIT",
      },
      {
        debtor: "Hadar",
        creditor: "Gat",
        amount: 185,
        paymentType: "Cash",
      },
      {
        debtor: "Yonatan",
        creditor: "Gat",
        amount: 129,
        paymentType: "BIT",
      },
      {
        debtor: "Dor",
        creditor: "Gat",
        amount: 78,
        paymentType: "BIT",
      },
      {
        debtor: "Dor",
        creditor: "Lerner",
        amount: 22,
        paymentType: "Cash",
      },
    ],
  },
  {
    _id: "App_Game_4",
    userID: "App_User_3",
    userGameID: 1,
    type: "Mixed",
    programRunTime: new Date("2024-09-03T19:47:00+03:00"),
    location: "Chips of Fury App",
    resolved: false,
    gameString:
      "Lior 50 413.5 , Sarah 250 257 , Yonatan 100 93.75 , MorIsMore 200 35.75 , Jon 200 0",
    totalCashOnTable: 800,
    gamePlayers: [
      {
        playerName: "Lior",
        buyIn: 50,
        cashOut: 413.5,
        profitLoss: 363.5,
      },
      {
        playerName: "Sarah",
        buyIn: 250,
        cashOut: 257,
        profitLoss: 7,
      },
      {
        playerName: "Yonatan",
        buyIn: 100,
        cashOut: 93.75,
        profitLoss: -6.25,
      },
      {
        playerName: "MorIsMore",
        buyIn: 200,
        cashOut: 35.75,
        profitLoss: -164.25,
      },
      {
        playerName: "Jon",
        buyIn: 200,
        cashOut: 0,
        profitLoss: -200,
      },
    ],
    gameDebts: [
      {
        debtor: "Jon",
        creditor: "Lior",
        amount: 200,
        paymentType: "BIT",
      },
      {
        debtor: "MorIsMore",
        creditor: "Lior",
        amount: 163.5,
        paymentType: "BIT",
      },
      {
        debtor: "MorIsMore",
        creditor: "Sarah",
        amount: 0.75,
        paymentType: "Cash",
      },
      {
        debtor: "Yonatan",
        creditor: "Sarah",
        amount: 6.25,
        paymentType: "BIT",
      },
    ],
  },
  {
    _id: "App_Game_5",
    userID: "App_User_3",
    userGameID: 2,
    type: "Mixed",
    programRunTime: new Date("2024-09-12T03:00:00+03:00"),
    location: "My Place",
    resolved: false,
    gameString: "MorIsMore 50 519 , Stav 250 281 , Ahmed 250 0 , Jeffery 250 0",
    totalCashOnTable: 800,
    gamePlayers: [
      {
        playerName: "MorIsMore",
        buyIn: 50,
        cashOut: 519,
        profitLoss: 469,
      },
      {
        playerName: "Stav",
        buyIn: 250,
        cashOut: 281,
        profitLoss: 31,
      },
      {
        playerName: "Jeffery",
        buyIn: 250,
        cashOut: 0,
        profitLoss: -250,
      },
      {
        playerName: "Ahmed",
        buyIn: 250,
        cashOut: 0,
        profitLoss: -250,
      },
    ],
    gameDebts: [
      {
        debtor: "Jeffery",
        creditor: "MorIsMore",
        amount: 250,
        paymentType: "Cash",
      },
      {
        debtor: "Ahmed",
        creditor: "MorIsMore",
        amount: 219,
        paymentType: "BIT",
      },
      {
        debtor: "Ahmed",
        creditor: "Stav",
        amount: 31,
        paymentType: "BIT",
      },
    ],
  },
  {
    _id: "App_Game_6",
    userID: "App_User_3",
    userGameID: 3,
    type: "Mixed",
    programRunTime: new Date("2024-09-28T21:50:00+03:00"),
    location: "George's Place",
    resolved: false,
    gameString:
      "Sarah 50 301 , George 50 55.25 , Ahmed 50 50 , MorIsMore 300 43.75",
    totalCashOnTable: 450,
    gamePlayers: [
      {
        playerName: "Sarah",
        buyIn: 50,
        cashOut: 301,
        profitLoss: 251,
      },
      {
        playerName: "George",
        buyIn: 50,
        cashOut: 55.25,
        profitLoss: 5.25,
      },
      {
        playerName: "Ahmed",
        buyIn: 50,
        cashOut: 50,
        profitLoss: 0,
      },
      {
        playerName: "MorIsMore",
        buyIn: 300,
        cashOut: 43.75,
        profitLoss: -256.25,
      },
    ],
    gameDebts: [
      {
        debtor: "MorIsMore",
        creditor: "Sarah",
        amount: 251,
        paymentType: "BIT",
      },
      {
        debtor: "MorIsMore",
        creditor: "George",
        amount: 5.25,
        paymentType: "BIT",
      },
    ],
  },
  {
    _id: "App_Game_7",
    userID: "App_User_2",
    userGameID: 1,
    type: "NLH (No Limit Hold'em)",
    programRunTime: new Date("2025-02-02T06:46:00+03:00"),
    location: "Shay's Place",
    resolved: true,
    resolvedString:
      "Extra chips (9₪) - Winners Lose Error - Total cash-out exceeds total buy-in - Winners forfeit excess winnings - The biggest winner 'David' covers all of the missing chips from his cashout (9₪)",
    gameString:
      "David 300 1654 , Alex 300 1370.5 , Yon 800 1757 , Osher 150 433 , Gal 150 430 , Barak 250 0 , Avi 1000 514.5 , NatiTheKing 1000 0 , Shay 2200 0",
    totalCashOnTable: 6150,
    gamePlayers: [
      {
        playerName: "David",
        buyIn: 300,
        cashOut: 1645,
        profitLoss: 1345,
      },
      {
        playerName: "Alex",
        buyIn: 300,
        cashOut: 1370.5,
        profitLoss: 1070.5,
      },
      {
        playerName: "Yon",
        buyIn: 800,
        cashOut: 1757,
        profitLoss: 957,
      },
      {
        playerName: "Osher",
        buyIn: 150,
        cashOut: 433,
        profitLoss: 283,
      },
      {
        playerName: "Gal",
        buyIn: 150,
        cashOut: 430,
        profitLoss: 280,
      },
      {
        playerName: "Barak",
        buyIn: 250,
        cashOut: 0,
        profitLoss: -250,
      },
      {
        playerName: "Avi",
        buyIn: 1000,
        cashOut: 514.5,
        profitLoss: -485.5,
      },
      {
        playerName: "NatiTheKing",
        buyIn: 1000,
        cashOut: 0,
        profitLoss: -1000,
      },
      {
        playerName: "Shay",
        buyIn: 2200,
        cashOut: 0,
        profitLoss: -2200,
      },
    ],
    gameDebts: [
      {
        debtor: "Shay",
        creditor: "David",
        amount: 1345,
        paymentType: "Bank transfer",
      },
      {
        debtor: "Shay",
        creditor: "Alex",
        amount: 855,
        paymentType: "Bank transfer",
      },
      {
        debtor: "NatiTheKing",
        creditor: "Alex",
        amount: 215.5,
        paymentType: "BIT",
      },
      {
        debtor: "NatiTheKing",
        creditor: "Yon",
        amount: 784.5,
        paymentType: "Cash",
      },
      {
        debtor: "Avi",
        creditor: "Yon",
        amount: 172.5,
        paymentType: "BIT",
      },
      {
        debtor: "Avi",
        creditor: "Osher",
        amount: 283,
        paymentType: "Cash",
      },
      {
        debtor: "Avi",
        creditor: "Gal",
        amount: 30,
        paymentType: "Cash",
      },
      {
        debtor: "Barak",
        creditor: "Gal",
        amount: 250,
        paymentType: "Cash",
      },
    ],
  },
  {
    _id: "App_Game_8",
    userID: "App_User_2",
    userGameID: 2,
    type: "NLH (No Limit Hold'em)",
    programRunTime: new Date("2025-03-08T03:45:00+03:00"),
    location: "Dor's Place",
    resolved: true,
    resolvedString:
      "Extra chips (10₪) - Winners Lose Error - Total cash-out exceeds total buy-in - Winners forfeit excess winnings - Direct modifications were applied to the game string (Matt 150 303.5)",
    gameString:
      "Hadar 50 477 , NatiTheKing 150 309.5 , Matt 150 303.5 , Liel 150 210 , Dor 250 0 , Shay 550 0",
    gameUserNote: "Shay friends visited.",
    totalCashOnTable: 1300,
    gamePlayers: [
      {
        playerName: "Hadar",
        buyIn: 50,
        cashOut: 477,
        profitLoss: 427,
      },
      {
        playerName: "NatiTheKing",
        buyIn: 150,
        cashOut: 309.5,
        profitLoss: 159.5,
      },
      {
        playerName: "Matt",
        buyIn: 150,
        cashOut: 303.5,
        profitLoss: 153.5,
      },
      {
        playerName: "Liel",
        buyIn: 150,
        cashOut: 210,
        profitLoss: 60,
      },
      {
        playerName: "Dor",
        buyIn: 250,
        cashOut: 0,
        profitLoss: -250,
      },
      {
        playerName: "Shay",
        buyIn: 550,
        cashOut: 0,
        profitLoss: -550,
      },
    ],
    gameDebts: [
      {
        debtor: "Shay",
        creditor: "NatiTheKing",
        amount: 159.5,
        paymentType: "BIT",
      },
      {
        debtor: "Shay",
        creditor: "Hadar",
        amount: 390.5,
        paymentType: "BIT",
      },
      {
        debtor: "Dor",
        creditor: "Hadar",
        amount: 36.5,
        paymentType: "BIT",
      },
      {
        debtor: "Dor",
        creditor: "Matt",
        amount: 153.5,
        paymentType: "Bank transfer",
      },
      {
        debtor: "Dor",
        creditor: "Liel",
        amount: 60,
        paymentType: "Cash",
      },
    ],
  },
  {
    _id: "App_Game_9",
    userID: "App_User_2",
    userGameID: 3,
    type: "PLO (Pot Limit Omaha)",
    programRunTime: new Date("2025-03-25T03:58:00+03:00"),
    location: "Eilat Casino",
    resolved: true,
    resolvedString:
      "Extra chips (50₪) - Winners Lose Error - Total cash-out exceeds total buy-in - Winners forfeit excess winnings - The biggest winner 'Gat' covers 59% of the missing chips from to his cashout (29.5₪), while the remainder is deducted equally from each winner's cashout (6.83₪ - Remainder: Gat (biggest winner) forfeits an extra (-0.01₪)",
    gameString:
      "Gat 200 531 , NatiTheKing 200 315 , Ron 50 123 , Yonatan 250 299.5 , Dor 200 131 , Nati 100 0 , Hadar 300 150.5 , Liel 200 0",
    gameUserNote: "David is one lucky guy...",
    totalCashOnTable: 1500,
    gamePlayers: [
      {
        playerName: "Gat",
        buyIn: 200,
        cashOut: 501.49,
        profitLoss: 301.49,
      },
      {
        playerName: "NatiTheKing",
        buyIn: 200,
        cashOut: 308.17,
        profitLoss: 108.17,
      },
      {
        playerName: "Ron",
        buyIn: 50,
        cashOut: 116.17,
        profitLoss: 66.17,
      },
      {
        playerName: "Yonatan",
        buyIn: 250,
        cashOut: 292.67,
        profitLoss: 42.67,
      },
      {
        playerName: "Dor",
        buyIn: 200,
        cashOut: 131,
        profitLoss: -69,
      },
      {
        playerName: "Nati",
        buyIn: 100,
        cashOut: 0,
        profitLoss: -100,
      },
      {
        playerName: "Hadar",
        buyIn: 300,
        cashOut: 150.5,
        profitLoss: -149.5,
      },
      {
        playerName: "Liel",
        buyIn: 200,
        cashOut: 0,
        profitLoss: -200,
      },
    ],
    gameDebts: [
      {
        debtor: "Liel",
        creditor: "NatiTheKing",
        amount: 108.17,
        paymentType: "BIT",
      },
      {
        debtor: "Liel",
        creditor: "Gat",
        amount: 91.83,
        paymentType: "BIT",
      },
      {
        debtor: "Hadar",
        creditor: "Gat",
        amount: 149.5,
        paymentType: "BIT",
      },
      {
        debtor: "Nati",
        creditor: "Gat",
        amount: 60.16,
        paymentType: "BIT",
      },
      {
        debtor: "Nati",
        creditor: "Ron",
        amount: 39.84,
        paymentType: "BIT",
      },
      {
        debtor: "Dor",
        creditor: "Ron",
        amount: 26.33,
        paymentType: "BIT",
      },
      {
        debtor: "Dor",
        creditor: "Yonatan",
        amount: 42.67,
        paymentType: "BIT",
      },
    ],
  },
]);

// Global data insert (insertOne) \\
db.Global.insertOne({
  _id: "Global",
  totalGamesRecorded: 9,
  totalProblemsSolved: 4,
  totalUsers: 3,
});
