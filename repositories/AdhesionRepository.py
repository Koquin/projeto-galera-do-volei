from exceptions.RatingConflictException import RatingConflictException

class AdhesionRepository:
    # Estrutura: { "organizer_email": [ list<RequestDto> ] }
    requests_by_organizer = {}

    @staticmethod
    async def addRequest(organizerEmail: str, requestDto):
        print("In AdhesionRepository, method: addRequest, variables:", organizerEmail, requestDto)

        if organizerEmail not in AdhesionRepository.requests_by_organizer:
            AdhesionRepository.requests_by_organizer[organizerEmail] = []

        requests_list = AdhesionRepository.requests_by_organizer[organizerEmail]

        for r in requests_list:
            if r.matchId == requestDto.matchId and r.username == requestDto.username:
                raise RatingConflictException()

        newId = len(requests_list) + 1
        requestDto.id = newId

        requests_list.append(requestDto)
        print("Request added successfully:", requestDto)
        return requestDto
    
    @staticmethod
    async def getRequestsByOrganizer(organizerEmail: str):
        print("In AdhesionRepository, method: getRequestsByOrganizer, variable:", organizerEmail)

        if organizerEmail not in AdhesionRepository.requests_by_organizer:
            return []

        return AdhesionRepository.requests_by_organizer[organizerEmail]
    
    @staticmethod
    async def getRequestById(organizerEmail: str, requestId: int):
        print("In AdhesionRepository, method: getRequestById, variables:", organizerEmail, requestId)
        requests = AdhesionRepository.requests_by_organizer.get(organizerEmail, [])
        for req in requests:
            if req.id == requestId:
                print("Request found:", req)
                return req
        print("Request not found for id:", requestId)
        return None

    @staticmethod
    async def respondToRequest(organizerEmail: str, requestId: int, response: int):
        print("In AdhesionRepository, method: respondToRequest, variables:", organizerEmail, requestId, response)
        requests = AdhesionRepository.requests_by_organizer.get(organizerEmail, [])
        for req in requests:
            if req.id == requestId:
                req.response = response
                print("Response updated successfully:", req)
                return req
        print("Request not found to respond:", requestId)
        return None