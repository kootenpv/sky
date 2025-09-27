import asyncio
from gql import gql, Client
from gql.transport.aiohttp import AIOHTTPTransport

async def get_substance_data(name):
    """
    Queries the PsychonautWiki API for information about a substance.
    """
    transport = AIOHTTPTransport(url="https://api.psychonautwiki.org/")

    async with Client(
        transport=transport, fetch_schema_from_transport=True
    ) as session:

        query = gql(
            """
            query($name: String!) {
                substances(query: $name) {
                    name
                    roas {
                        name
                        dose {
                            units
                            threshold
                            heavy
                            common { min max }
                            light { min max }
                            strong { min max }
                        }
                        duration {
                            afterglow { min max units }
                            comeup { min max units }
                            duration { min max units }
                            offset { min max units }
                            onset { min max units }
                            peak { min max units }
                            total { min max units }
                        }
                        bioavailability {
                            min max
                        }
                    }
                    effects {
                        name
                        url
                    }
                }
            }
        """
        )

        params = {"name": name}

        try:
            response = await session.execute(query, variable_values=params)
            return response.get("substances", [])
        except Exception as e:
            print(f"Error querying PsychonautWiki API: {e}")
            return []