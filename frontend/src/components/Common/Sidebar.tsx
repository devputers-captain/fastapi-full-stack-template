import { useAuth } from "@/hooks/useAuth"
import { Box, VStack } from "@chakra-ui/react"
import { Link } from "@tanstack/react-router"

export function Sidebar() {
  const { user } = useAuth()

  return (
    <Box w={64} borderRightWidth="1px" bg="gray.50" p={4}>
      <VStack align="stretch" gap={2}>
        <Link
          to="/"
          style={{ padding: "0.5rem 1rem", borderRadius: "0.375rem" }}
          activeProps={{
            style: { backgroundColor: "var(--chakra-colors-blue-100)" },
          }}
        >
          Dashboard
        </Link>

        <Link
          to="/items"
          style={{ padding: "0.5rem 1rem", borderRadius: "0.375rem" }}
          activeProps={{
            style: { backgroundColor: "var(--chakra-colors-blue-100)" },
          }}
        >
          Items
        </Link>

        {user?.is_superuser && (
          <Link
            to="/admin"
            style={{ padding: "0.5rem 1rem", borderRadius: "0.375rem" }}
            activeProps={{
              style: { backgroundColor: "var(--chakra-colors-blue-100)" },
            }}
          >
            Admin
          </Link>
        )}

        <Link
          to="/settings"
          style={{ padding: "0.5rem 1rem", borderRadius: "0.375rem" }}
          activeProps={{
            style: { backgroundColor: "var(--chakra-colors-blue-100)" },
          }}
        >
          Settings
        </Link>
      </VStack>
    </Box>
  )
}
