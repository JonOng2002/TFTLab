import React, { JSX, useEffect, useState } from 'react';
import styles from './Leaderboard.module.css';

type Row = {
    rank: number;
    name: string;
    score: number;
    games: number;
    losses: number;
    top4rate: string;
    streak: string;
};


export default function Leaderboard() {
    // Static data for reference
    // const rows: Row[] = Array.from({length: 10}, (_, i) => ({
    //     rank: i + 1,
    //     name: `Player ${i + 1}`,
    //     score: 1800 - i * 100,
    // }));

    const [rows, setRows] = useState<Row[]>([]);

    useEffect(() => {
        async function fetchData() {
            try {
                const response = await fetch('http://127.0.0.1:5000/leaderboard/challenger');
                const data = await response.json();
                const formattedData = data.entries.map((entry: any, index: number) => ({
                    rank: index + 1,
                    name: entry.name,
                    score: entry.leaguePoints + " LP",
                    games: (entry.wins + entry.losses),
                    losses: entry.losses,
                    top4rate: ((entry.wins / (entry.wins+entry.losses)) * 100).toFixed(2) + '%',
                    streak: entry.hotStreak ? "🔥" : "❄️"
                }));
                setRows(formattedData);
            } catch (error) {
                console.error('Error fetching leaderboard data:', error);
            }
        }
        fetchData();
    }, []);

    return (
        <div className={styles.leaderboardContainer}>
            <table className={styles.leaderboardTable}>
            <thead>
                <tr>
                    <th>Rank</th>
                    <th>Name</th>
                    <th>Score</th>
                    <th>Games</th>
                    <th>Losses</th>
                    <th>Top 4 Rate</th>
                    <th>Streak</th>
                </tr>
            </thead>
            <tbody>
                {rows.map(({ rank, name, score, games, losses, top4rate, streak }) => (
                <tr key={rank} className={styles.leaderboardRow}>
                    <td className={styles.leaderboardRank}>{rank}</td>
                    <td className={styles.leaderboardName}>{name}</td>
                    <td className={styles.leaderboardScore}>{score}</td>
                    <td className={styles.leaderboardWins}>{games}</td>
                    <td className={styles.leaderboardLosses}>{losses}</td>
                    <td className={styles.leaderboardTop4Rate}>{top4rate}</td>
                    <td className={styles.leaderboardStreak}>{streak}</td>
                </tr>
                ))}
            </tbody>
        </table>
        </div>
    );
}
