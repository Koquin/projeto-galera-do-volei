class MatchRepository:
    matches = [
        {
            "id": 1,
            "organizador": {"player": "Iago2", "email": "iago3@gmail.com"},
            "categoria": 0,
            "preco": 10.0,
            "local": "Quadra A",
            "data": "2025-10-17",
            "situacao": 0,
            "jogadores": ["Iago", "João", "Maria"]
        },
        {
            "id": 2,
            "organizador": {"player": "Ana", "email": "ana@gmail.com"},
            "categoria": 1,
            "preco": 20.0,
            "local": "Quadra B",
            "data": "2025-10-20",
            "situacao": 1,
            "jogadores": ["Ana", "Carlos"]
        }
    ]

    @staticmethod
    async def getAllMatches():
        return MatchRepository.matches.copy()

    @staticmethod
    async def getMatchById(matchId: int):
        print("In MatchRepository, method: getMatchById, variables: ", matchId)
        for match in MatchRepository.matches:
            if match["id"] == matchId:
                print("Match found:", match)
                return match
        return None

    @staticmethod
    async def createMatch(matchData: dict):
        newId = max([m["id"] for m in MatchRepository.matches], default=0) + 1
        matchData["id"] = newId
        MatchRepository.matches.append(matchData)
        return matchData

    @staticmethod
    async def deleteMatch(matchId: int):
        for index, match in enumerate(MatchRepository.matches):
            if match["id"] == matchId:
                return MatchRepository.matches.pop(index)
        return None

    @staticmethod
    async def getMatchesBySituacao(situacao: int):
        return [m for m in MatchRepository.matches if m["situacao"] == situacao]
    
    @staticmethod
    async def updateMatch(matchId: int, updatedData: dict):
        for i, match in enumerate(MatchRepository.matches):
            if match["id"] == matchId:
                MatchRepository.matches[i] = updatedData
                return updatedData
        return None
