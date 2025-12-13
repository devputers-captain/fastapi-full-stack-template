import { Box, Heading, SimpleGrid, Stat, Text, VStack } from "@chakra-ui/react"
import { createFileRoute } from "@tanstack/react-router"

export const Route = createFileRoute("/_layout/")({
  component: Dashboard,
})

function Dashboard() {
  return (
    <VStack gap={8} align="stretch">
      <Box>
        <Heading size="xl" mb={2}>
          Dashboard
        </Heading>
        <Text color="gray.600">Welcome to your FastAPI Full-Stack application</Text>
      </Box>

      <SimpleGrid columns={{ base: 1, md: 3 }} gap={6}>
        <Stat.Root>
          <Stat.Label>Total Users</Stat.Label>
          <Stat.ValueText>0</Stat.ValueText>
          <Stat.HelpText>Active users in the system</Stat.HelpText>
        </Stat.Root>

        <Stat.Root>
          <Stat.Label>Total Items</Stat.Label>
          <Stat.ValueText>0</Stat.ValueText>
          <Stat.HelpText>Items created</Stat.HelpText>
        </Stat.Root>

        <Stat.Root>
          <Stat.Label>API Status</Stat.Label>
          <Stat.ValueText>Online</Stat.ValueText>
          <Stat.HelpText>All systems operational</Stat.HelpText>
        </Stat.Root>
      </SimpleGrid>
    </VStack>
  )
}
