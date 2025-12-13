import { Button } from "@/components/ui/button"
import { useAuth } from "@/hooks/useAuth"
import { Box, Flex, Heading, Text } from "@chakra-ui/react"
import { useNavigate } from "@tanstack/react-router"

export function Navbar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate({ to: "/login" })
  }

  return (
    <Box borderBottomWidth="1px" bg="white">
      <Flex h={16} px={8} align="center" justify="space-between">
        <Heading size="md">FastAPI Template</Heading>
        
        <Flex align="center" gap={4}>
          <Text fontSize="sm">{user?.email}</Text>
          <Button size="sm" onClick={handleLogout}>
            Logout
          </Button>
        </Flex>
      </Flex>
    </Box>
  )
}
